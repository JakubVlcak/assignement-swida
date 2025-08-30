# Assignment Swida 

full-stack Transport Management System 

## Requirements
1. Docker
2. Docker Compose

## Setup instructions
1. Create .env file from .env.example and fill with env vars in root of repository
2. `docker compose up`
3. application started on localhost port 80


## Decisions
1. Models are using uuid's for security
2. For API calls used Axios because it has built-in error handling compared to Fetch API
3. Used Tailwind CSS for simple UI design.

## API Documentation 
API Documentation is at http://localhost:8000/swagger