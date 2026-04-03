#include <iostream>
#include <vector>
#include <string>
#include <cmath>
#include <algorithm>
#include <fstream>
#include <sstream>

using namespace std;

// ============================================================
// VECTOR EMBEDDING & SIMILARITY SEARCH
// ============================================================

// Mock embedding generator (in production, use ONNX/BERT model)
vector<float> generateEmbedding(const string& text) {
    vector<float> embedding(384, 0.0f);
    
    // Simple hash-based embedding (for demo)
    // In production, replace with actual neural network embedding
    for (size_t i = 0; i < text.length(); i++) {
        embedding[i % 384] = (float)text[i] / 256.0f + 0.5f;
    }
    
    // Normalize
    float sum = 0.0f;
    for (float& val : embedding) sum += val * val;
    float norm = sqrt(sum);
    if (norm > 0.0f) {
        for (float& val : embedding) val /= norm;
    }
    
    return embedding;
}

// Cosine similarity
float cosineSimilarity(const vector<float>& a, const vector<float>& b) {
    if (a.size() != b.size()) return -1.0f;
    
    float dotProduct = 0.0f;
    float normA = 0.0f;
    float normB = 0.0f;
    
    for (size_t i = 0; i < a.size(); i++) {
        dotProduct += a[i] * b[i];
        normA += a[i] * a[i];
        normB += b[i] * b[i];
    }
    
    if (normA == 0.0f || normB == 0.0f) return 0.0f;
    return dotProduct / (sqrt(normA) * sqrt(normB));
}

// ============================================================
// RAG ENGINE - MAIN LOGIC
// ============================================================

class RAGEngine {
private:
    vector<string> documentChunks;
    vector<vector<float>> embeddings;
    
public:
    RAGEngine() {
        // Initialize with default knowledge base
        initializeKnowledgeBase();
    }
    
    void initializeKnowledgeBase() {
        // Default documents for demo (replace with actual documents)
        documentChunks = {
            "The number of fishermen in Goa is around 90000.",
            "Fishing is a major occupation in coastal regions.",
            "Machine learning is a subset of artificial intelligence.",
            "Deep learning uses neural networks with multiple layers.",
            "RAG systems combine retrieval and generation for better accuracy.",
            "Vector embeddings represent text in high-dimensional space.",
            "Semantic search finds semantically similar documents.",
            "Python is widely used for machine learning applications.",
            "C++ provides high performance for computation-intensive tasks.",
            "Large Language Models are trained on billions of parameters."
        };
        
        // Generate embeddings for all chunks
        embeddings.clear();
        for (const string& chunk : documentChunks) {
            embeddings.push_back(generateEmbedding(chunk));
        }
    }
    
    string query(const string& userQuery, int topK = 3) {
        if (documentChunks.empty()) {
            return "Knowledge base is empty. Please upload documents.";
        }
        
        // Generate embedding for user query
        vector<float> queryEmbedding = generateEmbedding(userQuery);
        
        // Find top K matching chunks
        vector<pair<float, int>> similarities;
        
        for (size_t i = 0; i < embeddings.size(); i++) {
            float similarity = cosineSimilarity(queryEmbedding, embeddings[i]);
            similarities.push_back({similarity, i});
        }
        
        // Sort by similarity (descending)
        sort(similarities.rbegin(), similarities.rend());
        
        // Build response from top matches
        string response = "Based on the documents:\n\n";
        
        for (int i = 0; i < min(topK, (int)similarities.size()); i++) {
            int idx = similarities[i].second;
            float score = similarities[i].first;
            response += "• " + documentChunks[idx] + 
                       " (Relevance: " + to_string((int)(score * 100)) + "%)\n";
        }
        
        // Extract best answer from top result
        if (!similarities.empty() && similarities[0].first > 0.3f) {
            response += "\n[Best Match Selected as Answer]";
        }
        
        return response;
    }
    
    void addDocument(const string& document) {
        documentChunks.push_back(document);
        embeddings.push_back(generateEmbedding(document));
    }
    
    int getDocumentCount() const {
        return documentChunks.size();
    }
};

// ============================================================
// MAIN - COMMAND LINE INTERFACE
// ============================================================

int main(int argc, char* argv[]) {
    RAGEngine engine;
    
    if (argc < 2) {
        cerr << "Usage: " << argv[0] << " <query>" << endl;
        return 1;
    }
    
    // Combine all arguments as query
    string query;
    for (int i = 1; i < argc; i++) {
        query += string(argv[i]);
        if (i < argc - 1) query += " ";
    }
    
    // Process query and output result
    string result = engine.query(query);
    cout << result;
    
    return 0;
}
