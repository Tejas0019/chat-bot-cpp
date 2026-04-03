#!/usr/bin/env python3
"""
RAG System API Test Suite
Comprehensive testing of all endpoints
Run: python test_api.py
"""

import requests
import json
import time
import sys
from datetime import datetime

# Configuration
BASE_URL = "http://localhost:5000"
TIMEOUT = 10

# Color codes for output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_title(title):
    """Print formatted title"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{title.center(60)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")

def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}✓ {message}{Colors.END}")

def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}✗ {message}{Colors.END}")

def print_warning(message):
    """Print warning message"""
    print(f"{Colors.YELLOW}⚠ {message}{Colors.END}")

def print_info(message):
    """Print info message"""
    print(f"{Colors.BLUE}ℹ {message}{Colors.END}")

# ============================================================
# TEST FUNCTIONS
# ============================================================

def test_server_connectivity():
    """Test if server is reachable"""
    print_title("Test 1: Server Connectivity")
    
    try:
        response = requests.get(f"{BASE_URL}/", timeout=TIMEOUT)
        if response.status_code == 200:
            print_success(f"Server is running at {BASE_URL}")
            print_info(f"Response: {response.json()['status']}")
            return True
        else:
            print_error(f"Server returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error(f"Cannot connect to {BASE_URL}")
        print_warning("Make sure Flask server is running: python app.py")
        return False
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        return False

def test_health_endpoint():
    """Test health check endpoint"""
    print_title("Test 2: Health Check")
    
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=TIMEOUT)
        
        if response.status_code == 200:
            data = response.json()
            print_success("Health check passed")
            print_info(f"Status: {data.get('status', 'N/A')}")
            print_info(f"RAG Engine: {data.get('rag_engine', 'N/A')}")
            print_info(f"API Version: {data.get('api_version', 'N/A')}")
            return True
        else:
            print_error(f"Health check failed with status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Health check error: {str(e)}")
        return False

def test_query_endpoint():
    """Test query endpoint"""
    print_title("Test 3: Query Endpoint")
    
    test_queries = [
        "What is machine learning?",
        "Tell me about RAG systems",
        "How does fishing work?",
    ]
    
    try:
        for query in test_queries:
            print_info(f"Querying: {query}")
            
            response = requests.post(
                f"{BASE_URL}/query",
                json={"query": query},
                timeout=TIMEOUT
            )
            
            if response.status_code == 200:
                data = response.json()
                print_success(f"Query processed successfully")
                
                # Show abbreviated response
                answer = data.get('answer', '')
                if len(answer) > 100:
                    print_info(f"Answer: {answer[:100]}...")
                else:
                    print_info(f"Answer: {answer}")
                
                print_info(f"Status: {data.get('status', 'N/A')}")
            else:
                print_error(f"Query failed with status {response.status_code}")
                print_info(f"Response: {response.text}")
                return False
        
        return True
    except Exception as e:
        print_error(f"Query test error: {str(e)}")
        return False

def test_query_validation():
    """Test query input validation"""
    print_title("Test 4: Query Validation")
    
    test_cases = [
        ("", True, "Empty query"),
        ("x" * 501, True, "Too long query (>500 chars)"),
        ("Valid query", False, "Valid query"),
    ]
    
    success_count = 0
    
    for query, should_fail, description in test_cases:
        try:
            response = requests.post(
                f"{BASE_URL}/query",
                json={"query": query},
                timeout=TIMEOUT
            )
            
            if should_fail:
                if response.status_code != 200:
                    print_success(f"Correctly rejected: {description}")
                    success_count += 1
                else:
                    print_error(f"Should have rejected: {description}")
            else:
                if response.status_code == 200:
                    print_success(f"Correctly accepted: {description}")
                    success_count += 1
                else:
                    print_error(f"Should have accepted: {description}")
        except Exception as e:
            print_error(f"Validation test error: {str(e)}")
    
    return success_count == len(test_cases)

def test_stats_endpoint():
    """Test statistics endpoint"""
    print_title("Test 5: Statistics Endpoint")
    
    try:
        response = requests.get(f"{BASE_URL}/stats", timeout=TIMEOUT)
        
        if response.status_code == 200:
            data = response.json()
            print_success("Stats endpoint working")
            print_info(f"Documents uploaded: {data.get('documents_uploaded', 0)}")
            print_info(f"Max query length: {data.get('max_query_length', 0)}")
            print_info(f"Max results: {data.get('max_results', 0)}")
            return True
        else:
            print_error(f"Stats endpoint failed with status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Stats test error: {str(e)}")
        return False

def test_error_handling():
    """Test error handling"""
    print_title("Test 6: Error Handling")
    
    try:
        # Test invalid JSON
        response = requests.post(
            f"{BASE_URL}/query",
            data="invalid json",
            headers={"Content-Type": "application/json"},
            timeout=TIMEOUT
        )
        
        if response.status_code >= 400:
            print_success("Error handling for invalid JSON works")
        else:
            print_warning("May not have caught invalid JSON")
        
        # Test missing query parameter
        response = requests.post(
            f"{BASE_URL}/query",
            json={},
            timeout=TIMEOUT
        )
        
        if response.status_code >= 400:
            print_success("Error handling for missing parameter works")
            return True
        else:
            print_error("Missing parameter not caught")
            return False
    except Exception as e:
        print_error(f"Error handling test error: {str(e)}")
        return False

def test_performance():
    """Test performance"""
    print_title("Test 7: Performance Benchmark")
    
    try:
        query = "What is machine learning?"
        
        # Warm up
        requests.post(f"{BASE_URL}/query", json={"query": query}, timeout=TIMEOUT)
        
        # Benchmark
        times = []
        num_requests = 5
        
        for i in range(num_requests):
            start = time.time()
            response = requests.post(
                f"{BASE_URL}/query",
                json={"query": query},
                timeout=TIMEOUT
            )
            elapsed = (time.time() - start) * 1000  # Convert to ms
            times.append(elapsed)
            
            print_info(f"Request {i+1}: {elapsed:.2f}ms")
        
        avg_time = sum(times) / len(times)
        max_time = max(times)
        min_time = min(times)
        
        print_success(f"Average response time: {avg_time:.2f}ms")
        print_info(f"Min: {min_time:.2f}ms, Max: {max_time:.2f}ms")
        
        if avg_time < 200:
            print_success("Performance is good (< 200ms average)")
            return True
        else:
            print_warning(f"Performance could be improved (average: {avg_time:.2f}ms)")
            return False
    
    except Exception as e:
        print_error(f"Performance test error: {str(e)}")
        return False

def test_concurrent_queries():
    """Test concurrent query handling"""
    print_title("Test 8: Concurrent Requests")
    
    try:
        from concurrent.futures import ThreadPoolExecutor
        
        def send_query(query_num):
            response = requests.post(
                f"{BASE_URL}/query",
                json={"query": f"Test query {query_num}"},
                timeout=TIMEOUT
            )
            return response.status_code == 200
        
        with ThreadPoolExecutor(max_workers=5) as executor:
            results = list(executor.map(send_query, range(5)))
        
        successful = sum(results)
        print_success(f"Concurrent requests: {successful}/5 successful")
        
        return successful == 5
    
    except Exception as e:
        print_error(f"Concurrent test error: {str(e)}")
        return False

# ============================================================
# MAIN TEST RUNNER
# ============================================================

def run_all_tests():
    """Run all tests and report results"""
    
    print(f"\n{Colors.BOLD}{Colors.BLUE}")
    print("╔" + "="*58 + "╗")
    print("║" + " RAG SYSTEM - API TEST SUITE ".center(58) + "║")
    print("║" + f" {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ".center(58) + "║")
    print("╚" + "="*58 + "╝")
    print(Colors.END)
    
    tests = [
        ("Server Connectivity", test_server_connectivity),
        ("Health Check", test_health_endpoint),
        ("Query Endpoint", test_query_endpoint),
        ("Query Validation", test_query_validation),
        ("Statistics", test_stats_endpoint),
        ("Error Handling", test_error_handling),
        ("Performance", test_performance),
        ("Concurrent Requests", test_concurrent_queries),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print_error(f"Unexpected error in {test_name}: {str(e)}")
            results.append((test_name, False))
    
    # Print summary
    print_title("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = f"{Colors.GREEN}PASS{Colors.END}" if result else f"{Colors.RED}FAIL{Colors.END}"
        print(f"  {test_name:<30} {status}")
    
    print(f"\n{Colors.BOLD}Total: {passed}/{total} tests passed{Colors.END}\n")
    
    if passed == total:
        print_success("All tests passed! System is ready.")
        return 0
    else:
        print_error(f"{total - passed} test(s) failed.")
        return 1

# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    try:
        exit_code = run_all_tests()
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user.")
        sys.exit(1)
