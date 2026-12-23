# REST API Reference

Start the FastAPI server:

```bash
uvicorn interfaces.api.app:app --host 127.0.0.1 --port 8000
```

Interactive OpenAPI docs: `http://127.0.0.1:8000/docs`

## Key Endpoints
- `GET /api/v1/health`
- `GET /api/v1/agents` & `GET /api/v1/agents/{agent_id}`
- `GET /api/v1/skills`, `GET /api/v1/skills/{skill_id}`, `POST /api/v1/skills/install`, `DELETE /api/v1/skills/{skill_id}`
- `GET /api/v1/models`, `GET /api/v1/models/providers?group=local|indian|chinese|global`, `POST /api/v1/models/configure`
- `GET /api/v1/tools`
- `POST /api/v1/research`, `POST /api/v1/research/{id}/upload` (`human_approved=true`), `POST /api/v1/research/{id}/execute`, `GET /api/v1/research/{id}/export?fmt=markdown|json`
- `POST /api/v1/verification`
- `GET /api/v1/system/status`
