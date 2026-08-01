AI_NOTES.md
AI Tools Used

I used ChatGPT throughout this assignment as a learning and development assistant. It helped me understand the project requirements, structure the FastAPI application, and troubleshoot issues I encountered while building the API.

What AI Helped With
Explaining how to structure a FastAPI project.
Generating an initial version of the API endpoints.
Helping me debug errors, especially Python indentation issues.
Suggesting a basic test structure using pytest.
Assisting with the README and project documentation.
What I Verified or Changed

I didn't rely on the AI output without checking it. I tested every endpoint using FastAPI's Swagger UI (/docs) and fixed issues that came up during development. I verified that adding, listing, filtering, deleting expenses, calculating totals, and the monthly summary endpoint all worked correctly. I also ran the test suite with pytest and confirmed that all tests passed before finishing the project.

AI Suggestions I Didn't Use

One suggestion was to replace the JSON file with a SQLite database using SQLAlchemy. Although that would make the application more scalable and closer to a production setup, I decided not to implement it because the assignment explicitly mentioned that storing data in a local JSON file was acceptable.