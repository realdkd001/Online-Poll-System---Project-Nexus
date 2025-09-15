
#  Online Poll System Backend – ProDev Backend

## Overview

The **Online Poll System Backend** is a Django + PostgreSQL powered API that enables users to **create polls, cast votes, and view real-time results**. It is designed for applications that require **frequent data processing and real-time updates**, such as online surveys, elections, and feedback systems.

This project emphasizes:

* **Scalable API development** for polls and voting.
* **Efficient database design** optimized for real-time result computation.
* **Comprehensive API documentation** with Swagger.

---

## Project Goals

* **API Development:** Build endpoints for poll creation, voting, and results.
* **Database Efficiency:** Optimize schemas for scalable vote counting.
* **Documentation:** Provide interactive Swagger docs at `/api/docs`.

---

## Technologies Used

* **Django** – High-level Python web framework.
* **PostgreSQL** – Relational database for storing polls and votes.
* **Swagger (drf-yasg)** – API documentation.

---

## Key Features

1. **Poll Management**

   * Create and manage polls with multiple options.
   * Store metadata (title, creation date, expiry).

2. **Voting System**

   * Cast votes for specific poll options.
   * Prevent duplicate voting.

3. **Result Computation**

   * Real-time calculation of votes per option.
   * Optimized queries for scalability.

4. **API Documentation**

   * Swagger UI available at `/api/docs`.

---

## API Routes

### Poll Management

| Method     | Endpoint                | Description                              |
| ---------- | ----------------------- | ---------------------------------------- |
| **POST**   | `/api/polls/`           | Create a new poll with multiple options. |
| **GET**    | `/api/polls/`           | Get a list of all active polls.          |
| **GET**    | `/api/polls/{poll_id}/` | Get details of a single poll.            |
| **DELETE** | `/api/polls/{poll_id}/` | Delete a poll *(admin only)*.            |

### Voting

| Method   | Endpoint                      | Description                                   |
| -------- | ----------------------------- | --------------------------------------------- |
| **POST** | `/api/votes/{poll_id}/vote/`  | Cast a vote for a poll option.                |
| **GET**  | `/api/votes/{poll_id}/votes/` | Get all votes for a poll *(admin/debug use)*. |

###  Results

| Method  | Endpoint                        | Description                   |
| ------- | ------------------------------- | ----------------------------- |
| **GET** | `/api/results/{poll_id}/results/` | Fetch real-time poll results. |

###  Documentation

| Method  | Endpoint     | Description                   |
| ------- | ------------ | ----------------------------- |
| **GET** | `/api/docs/` | Swagger interactive API docs. |

---

## Example Request/Response

### Create Poll

**POST** `/api/polls/`

```json
{
  "title": "Which framework do you prefer?",
  "options": ["Django", "Flask", "FastAPI"],
  "expiry_date": "2025-12-31T23:59:59Z"
}
```

**Response:**

```json
{
  "id": 1,
  "title": "Which framework do you prefer?",
  "options": [
    {"id": 1, "text": "Django"},
    {"id": 2, "text": "Flask"},
    {"id": 3, "text": "FastAPI"}
  ],
  "created_at": "2025-09-15T10:00:00Z",
  "expiry_date": "2025-12-31T23:59:59Z"
}
```

### Cast Vote

**POST** `/api/votes/1/vote/`

```json
{
  "option_id": 2
}
```

**Response:**

```json
{
  "message": "Vote cast successfully."
}
```

### Get Results

**GET** `/api/results/1/results/`

```json
{
  "poll_id": 1,
  "title": "Which framework do you prefer?",
  "results": [
    {"option": "Django", "votes": 120},
    {"option": "Flask", "votes": 90},
    {"option": "FastAPI", "votes": 60}
  ]
}
```

---

## Copyright

© 2025 ALX, All rights reserved.

---