# Security baseline – 2026-12-21

- Anonymous `GET /recipes` returns all recipes, including ones that were intended to be secret (before delete).
- Anonymous `GET /recipes/1` returns full details of recipe 1.
- Anonymous `PATCH /recipes/1` updates the title successfully and returns 200 OK with the new data.
- Anonymous `DELETE /recipes/3` deletes the recipe successfully (204 NO CONTENT), and it no longer appears in `GET /recipes`.