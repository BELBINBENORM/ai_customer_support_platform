# AI Customer Support Agent Platform

End-to-end FastAPI agent with RAG, conversation memory, customer/order tools, ticket API, escalation and audit records.

Run: `cp .env.example .env && docker compose up --build` then open `/docs`.

Production upgrade: replace lexical retrieval with embeddings + pgvector hybrid search, add explicit LangGraph state transitions, authentication, tracing and a labelled evaluation set.
