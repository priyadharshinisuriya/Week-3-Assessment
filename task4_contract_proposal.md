# Technical Proposal: Contract Question Answering System

## 1. Problem Statement

Employees and business teams need to find information from lengthy contracts. Reading a 60-page contract manually takes time and makes it difficult to locate specific clauses.

The proposed solution is a Contract Question Answering System that allows users to ask questions in natural language and receive answers supported by relevant contract sections.

## 2. Recommended Approach

I recommend **Retrieval-Augmented Generation (RAG) with an LLM**.

The system will:
1. Accept and process a 60-page contract PDF.
2. Extract text and divide it into smaller sections or chunks.
3. Convert the chunks into embeddings.
4. Store the embeddings in a vector database.
5. Retrieve the most relevant contract sections when a user asks a question.
6. Send the retrieved information to an LLM to generate an answer.
7. Display the answer with supporting clauses and page references.

The system should say "I don't know" when the contract does not contain sufficient information.

## 3. Data Requirements

- Contract PDF documents.
- Extracted contract text and page numbers.
- Contract metadata, such as contract ID and version.
- Embeddings and vector database.
- Sample employee questions and verified answers for evaluation.
- Access permissions to ensure users only access authorized contracts.

Contract updates must be processed so that answers use the latest approved version.

## 4. Evaluation Metrics and Targets

| Metric | Target |
|---|---|
| Answer correctness | At least 90% |
| Retrieval precision | At least 90% |
| Citation accuracy | At least 95% |
| Unsupported answers | Below 5% |

Evaluation will use a test set of questions with answers verified by a contract expert.

## 5. Estimated Build Time

Estimated development time: **3–4 weeks**.

- Week 1: PDF processing and text extraction.
- Week 2: Chunking, embeddings and vector database setup.
- Week 3: LLM integration, answer generation and citations.
- Week 4: Testing, evaluation, access control and improvements.

## 6. Key Trade-offs

**Advantages:**
- Faster contract information retrieval.
- Answers are supported by contract sections.
- Reduces manual document searching.
- Easier to update than training a model from scratch.

**Limitations:**
- Incorrect retrieval can produce incorrect answers.
- LLMs may still generate unsupported information.
- Document processing and API usage create costs.
- Confidential contracts require strong access controls.

## 7. Conclusion

RAG with an LLM is the recommended approach because it combines document retrieval with natural-language answering. It is more suitable than plain keyword search for understanding complex questions and more practical than fine-tuning for frequently updated contracts.

Important legal or business decisions must always be reviewed by a qualified human.