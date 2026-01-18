# Job Portal Project - Complete Learning Roadmap

## Django + DRF + React + TypeScript + MySQL + MongoDB + Redis + Elasticsearch + Docker

---

# PROJECT OVERVIEW

## What We're Building

A **Job Portal Platform** (similar to LinkedIn Jobs, Indeed) where:

## Why This Project?

| Reason Explanation        |
| ------------------------- | ------------------------------------------------------------------------------------- |
| **Real-world complexity** | Job portals have authentication, search, file uploads, notifications                  |
| **Multiple user roles**   | Learn role-based access control (RBAC) which every enterprise app needs               |
| **Multiple databases**    | Natural use SQL (users, jobs), NoSQL (resumes), Search (Elasticsearch), Cache (Redis) |

## Who Benefits From Each Feature?

| User Type      | Their Goals                 | Features They Need                                                   |
| -------------- | --------------------------- | -------------------------------------------------------------------- |
| **Job Seeker** | Find jobs, get hired        | Profile, Resume, Job Search, Applications, Notifications             |
| **Employer**   | Find talent, fill positions | Company Profile, Job Posts, Candidate Search, Application Management |
| **Admin**      | Platform management         | User Management, Analytics, Content Moderation                       |

---

# PHASE 1: FOUNDATION & USER AUTHENTICATION

## Duration: Week 1-2 (Days 1-10)

---

## What to Build

### 1.1 Project Structure

```
job-portal/
├── backend/           # Django + DRF
├── frontend/          # React + TypeScript
├── docker/            # Docker configurations
└── docs/              # Documentation
```

### 1.2 Custom User Model

**What:** A User model with email-based authentication (not username) with roles.

**Fields to include:**

- email (primary identifier)
- password (hashed)
- first_name, last_name
- phone
- avatar (profile picture)
- role (job_seeker / employer / admin)
- email_verified (boolean)
- is_active, is_staff
- date_joined, last_login

---

## Why We Need This

### Why Custom User Model?

| Default Django User     | Custom User Model                             |
| ----------------------- | --------------------------------------------- |
| Uses username for login | Uses email for login (industry standard)      |
| Limited fields          | Add any fields you need (phone, role, avatar) |
| Hard to change later    | Full control from start                       |

**CRITICAL:** Django documentation explicitly states you should ALWAYS create a custom User model at the start of any project. Changing it later requires complex database migrations.

### Why Email Authentication?

| Username Auth           | Email Auth                                                 |
| ----------------------- | ---------------------------------------------------------- |
| Users forget usernames  | Everyone remembers their email                             |
| Extra field to remember | One less thing to remember                                 |
| Old-fashioned           | Modern standard (Google, Facebook, LinkedIn all use email) |

### Why User Roles?

Different users need different permissions:

| Role           | Can Do                       | Cannot Do                        |
| -------------- | ---------------------------- | -------------------------------- |
| **Job Seeker** | Apply to jobs, create resume | Post jobs, view all applications |
| **Employer**   | Post jobs, view applicants   | Apply to jobs                    |
| **Admin**      | Everything                   | N/A                              |

Without roles, you'd need separate user tables or complex permission logic.

---

## For Whom

| Component          | Who Uses It | Why They Need It                  |
| ------------------ | ----------- | --------------------------------- |
| Registration       | Everyone    | Entry point to the platform       |
| Email verification | Platform    | Prevent fake accounts, spam       |
| Role selection     | Users       | Determines their experience       |
| Profile            | Users       | Present themselves professionally |
| Avatar upload      | Users       | Personal branding                 |

---

## 1.3 Authentication System (JWT)

**What to Build:**

- Registration endpoint
- Login endpoint (returns JWT tokens)
- Logout endpoint (blacklists refresh token)
- Token refresh endpoint
- Password change endpoint
- Password reset (via email)

**JWT Token Structure:**

```
Access Token (short-lived: 15-60 minutes)
├── Used for API requests
├── Contains user ID, email, role
└── Stored in memory (frontend)

Refresh Token (long-lived: 7-30 days)
├── Used only to get new access tokens
├── Stored securely (httpOnly cookie)
└── Blacklisted on logout
```

---

## Why JWT Authentication?

### Session vs JWT Comparison

| Session-Based                       | JWT-Based                             |
| ----------------------------------- | ------------------------------------- |
| Server stores session data          | Server is stateless                   |
| Requires session storage (DB/Redis) | Token contains all info               |
| Hard to scale (sticky sessions)     | Easy to scale (any server can verify) |
| Good for server-rendered apps       | Perfect for SPAs and mobile apps      |
| CSRF vulnerable                     | CSRF immune                           |

### Why Two Tokens?

| If Single Token                      | With Access + Refresh                                  |
| ------------------------------------ | ------------------------------------------------------ |
| Long-lived = security risk if stolen | Access token stolen = limited damage (expires quickly) |
| Short-lived = constant re-login      | Refresh token gets new access tokens seamlessly        |
| No way to revoke                     | Refresh token can be blacklisted on logout             |

---

## For Whom

| Feature          | Who Benefits        | How                                       |
| ---------------- | ------------------- | ----------------------------------------- |
| JWT Auth         | Frontend developers | Stateless, easy to implement              |
| JWT Auth         | Mobile app (future) | Same tokens work for mobile               |
| Token refresh    | Users               | Seamless experience, no constant re-login |
| Logout/Blacklist | Security team       | Compromised tokens can be revoked         |

---

## Phase 1 Learning Outcomes

By completing Phase 1, you will understand:

| Concept                  | What You'll Learn                             |
| ------------------------ | --------------------------------------------- |
| Django Project Structure | How to organize a professional Django project |
| Custom User Models       | Extending Django's auth system                |
| Django ORM               | Creating models, migrations, queries          |
| DRF Serializers          | Validating input, transforming output         |
| DRF Views                | Handling HTTP requests                        |
| JWT Flow                 | Industry-standard authentication              |
| Password Security        | Hashing, validation, secure storage           |

---

# PHASE 2: CORE BUSINESS MODELS (MySQL)

## Duration: Week 3-4 (Days 11-20)

---

## What to Build

### 2.1 Company Model

**Fields:**

- name
- slug (URL-friendly name)
- description
- website
- logo
- industry
- company_size (1-10, 11-50, 51-200, 201-500, 500+)
- founded_year
- headquarters_location
- owner (FK to User - the employer who created it)
- is_verified (admin-verified companies)
- created_at, updated_at

### 2.2 Job Posting Model

**Fields:**

- company (FK)
- title
- slug
- description (rich text)
- requirements (rich text)
- responsibilities (rich text)
- job_type (full-time, part-time, contract, internship)
- experience_level (entry, mid, senior, lead)
- salary_min, salary_max
- salary_currency
- is_salary_visible
- location
- is_remote
- skills_required (M2M to Skills)
- application_deadline
- is_active
- views_count
- created_at, updated_at

### 2.3 Job Application Model

**Fields:**

- job (FK)
- applicant (FK to User)
- cover_letter
- resume_url (link to uploaded resume)
- status (pending, reviewed, shortlisted, interview, offered, rejected, withdrawn)
- status_changed_at
- employer_notes (internal notes)
- applied_at
- updated_at

**Unique constraint:** One user can apply to a job only once.

### 2.4 Job Seeker Profile Model

**Fields:**

- user (OneToOne)
- headline (e.g., "Senior Python Developer")
- summary
- skills (M2M)
- experience_years
- current_salary
- expected_salary
- preferred_locations (JSON array)
- preferred_job_types (JSON array)
- is_open_to_work
- profile_completion_percentage

### 2.5 Supporting Models

**Skill Model:**

- name
- slug
- category (programming, soft-skill, tool, etc.)

**Location Model:**

- city
- state
- country
- is_remote (for remote option)

---

## Why We Need These Models

### Why Separate Company from User?

| Without Company Model                                     | With Company Model                        |
| --------------------------------------------------------- | ----------------------------------------- |
| Employer profile mixed with user                          | Clean separation of concerns              |
| Can't have multiple admins per company                    | Multiple employers can manage one company |
| Company info duplicated if employer has multiple accounts | Single source of truth                    |

### Why Job Posting Has So Many Fields?

Each field serves a specific search/filter purpose:

| Field            | Used For                           |
| ---------------- | ---------------------------------- |
| job_type         | Filter: "Show only full-time jobs" |
| experience_level | Filter: "Show entry-level jobs"    |
| salary_min/max   | Filter: "Jobs paying 50k-80k"      |
| is_remote        | Filter: "Remote jobs only"         |
| skills_required  | Filter: "Jobs requiring Python"    |
| location         | Filter: "Jobs in Bangalore"        |
| is_active        | Hide closed positions              |
| views_count      | Analytics, popularity sorting      |

### Why Application Status Tracking?

Both parties need to know where things stand:

| Status      | Meaning for Job Seeker         | Meaning for Employer        |
| ----------- | ------------------------------ | --------------------------- |
| pending     | "They received my application" | "New application to review" |
| reviewed    | "They looked at it"            | "I've seen this"            |
| shortlisted | "I'm being considered!"        | "Potential candidate"       |
| interview   | "Interview scheduled"          | "Moving forward"            |
| offered     | "I got an offer!"              | "Offer extended"            |
| rejected    | "Not selected"                 | "Not a fit"                 |
| withdrawn   | "I withdrew"                   | "Candidate not interested"  |

### Why Profile Completion Percentage?

| Without                         | With                                       |
| ------------------------------- | ------------------------------------------ |
| Users leave profiles incomplete | Gamification encourages completion         |
| Hard to show "quality" profiles | Can prioritize complete profiles in search |
| No guidance for users           | Users know what's missing                  |

---

## For Whom

| Model              | Primary User               | Secondary User                 |
| ------------------ | -------------------------- | ------------------------------ |
| Company            | Employer (creates/manages) | Job Seeker (views)             |
| Job Posting        | Employer (creates)         | Job Seeker (searches, applies) |
| Application        | Job Seeker (creates)       | Employer (reviews)             |
| Job Seeker Profile | Job Seeker (creates)       | Employer (searches)            |
| Skills             | Everyone                   | System (for matching)          |

---

## 2.6 API Endpoints to Build

### Company APIs

```
GET    /api/companies/              - List companies (public, paginated)
POST   /api/companies/              - Create company (employer only)
GET    /api/companies/{slug}/       - Company details (public)
PATCH  /api/companies/{slug}/       - Update company (owner only)
DELETE /api/companies/{slug}/       - Delete company (owner only)
GET    /api/companies/{slug}/jobs/  - Jobs at this company (public)
```

### Job APIs

```
GET    /api/jobs/                   - List/search jobs (public)
POST   /api/jobs/                   - Create job (employer with company)
GET    /api/jobs/{slug}/            - Job details (public)
PATCH  /api/jobs/{slug}/            - Update job (owner only)
DELETE /api/jobs/{slug}/            - Delete job (owner only)
POST   /api/jobs/{slug}/apply/      - Apply to job (job seeker only)
GET    /api/jobs/{slug}/applicants/ - View applicants (job owner only)
```

### Application APIs

```
GET    /api/applications/           - My applications (job seeker)
GET    /api/applications/{id}/      - Application details
PATCH  /api/applications/{id}/      - Update status (employer)
DELETE /api/applications/{id}/      - Withdraw application (job seeker)
```

### Profile APIs

```
GET    /api/profile/                - Get my job seeker profile
POST   /api/profile/                - Create profile
PATCH  /api/profile/                - Update profile
GET    /api/candidates/             - Search candidates (employer only)
GET    /api/candidates/{id}/        - View candidate profile (employer only)
```

---

## Why These Specific Endpoints?

### RESTful Design Principles

| Principle                    | Example                                             |
| ---------------------------- | --------------------------------------------------- |
| Use nouns, not verbs         | `/jobs/` not `/getJobs/`                            |
| Use HTTP methods for actions | `POST /jobs/` = create, `GET /jobs/` = list         |
| Nest related resources       | `/companies/{id}/jobs/` = jobs belonging to company |
| Use plural names             | `/jobs/` not `/job/`                                |

### Permission Matrix

| Endpoint          | Anonymous | Job Seeker | Employer      | Admin |
| ----------------- | --------- | ---------- | ------------- | ----- |
| List jobs         | ✅        | ✅         | ✅            | ✅    |
| View job details  | ✅        | ✅         | ✅            | ✅    |
| Apply to job      | ❌        | ✅         | ❌            | ❌    |
| Create job        | ❌        | ❌         | ✅            | ✅    |
| View applicants   | ❌        | ❌         | ✅ (own jobs) | ✅    |
| Search candidates | ❌        | ❌         | ✅            | ✅    |

---

## Phase 2 Learning Outcomes

| Concept             | What You'll Learn                      |
| ------------------- | -------------------------------------- |
| Database Design     | Relationships, normalization, indexes  |
| Django ORM Advanced | Complex queries, annotations, prefetch |
| DRF Permissions     | Custom permission classes              |
| DRF Filtering       | django-filter, search, ordering        |
| DRF Pagination      | Handling large datasets                |
| Nested Serializers  | Related object serialization           |
| ViewSets & Routers  | Cleaner API organization               |

---

# PHASE 3: MONGODB INTEGRATION

## Duration: Week 5-6 (Days 21-30)

---

## What to Build

### 3.1 Resume Document (MongoDB)

**Structure:**

```
{
  "user_id": "uuid",
  "personal_info": {
    "headline": "Senior Software Engineer",
    "summary": "10+ years experience...",
    "current_location": "Bangalore",
    "willing_to_relocate": true
  },
  "experience": [
    {
      "id": "uuid",
      "company": "Google",
      "title": "Software Engineer",
      "location": "Mountain View",
      "start_date": "2020-01",
      "end_date": null,
      "is_current": true,
      "description": "Building search...",
      "technologies": ["Python", "Go", "Kubernetes"]
    }
  ],
  "education": [
    {
      "id": "uuid",
      "institution": "IIT Delhi",
      "degree": "B.Tech",
      "field": "Computer Science",
      "start_year": 2012,
      "end_year": 2016,
      "grade": "8.5 CGPA"
    }
  ],
  "skills": [
    {"name": "Python", "level": "expert", "years": 8},
    {"name": "Django", "level": "expert", "years": 6}
  ],
  "certifications": [
    {
      "name": "AWS Solutions Architect",
      "issuer": "Amazon",
      "issue_date": "2023-01",
      "expiry_date": "2026-01",
      "credential_url": "https://..."
    }
  ],
  "projects": [
    {
      "name": "E-commerce Platform",
      "description": "Built a scalable...",
      "technologies": ["Django", "React", "PostgreSQL"],
      "url": "https://github.com/..."
    }
  ],
  "languages": [
    {"language": "English", "proficiency": "native"},
    {"language": "Hindi", "proficiency": "fluent"}
  ],
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-15T00:00:00Z"
}
```

### 3.2 Activity Log (MongoDB)

**Structure:**

```
{
  "user_id": "uuid",
  "action": "job_view",
  "resource_type": "job",
  "resource_id": "job-uuid",
  "metadata": {
    "job_title": "Python Developer",
    "company": "TechCorp",
    "source": "search"
  },
  "ip_address": "192.168.1.1",
  "user_agent": "Mozilla/5.0...",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### 3.3 Saved Jobs / Bookmarks (MongoDB)

**Structure:**

```
{
  "user_id": "uuid",
  "saved_jobs": [
    {
      "job_id": "uuid",
      "saved_at": "2024-01-15T10:30:00Z",
      "notes": "Good salary, apply next week"
    }
  ],
  "saved_searches": [
    {
      "query": "Python developer remote",
      "filters": {"job_type": "full-time", "is_remote": true},
      "created_at": "2024-01-10T00:00:00Z",
      "alert_enabled": true
    }
  ]
}
```

---

## Why MongoDB for These Features?

### SQL vs MongoDB Decision Matrix

| Data Characteristic          | Use SQL (MySQL) | Use MongoDB |
| ---------------------------- | --------------- | ----------- |
| Fixed schema                 | ✅              |             |
| Relationships needed         | ✅              |             |
| ACID transactions critical   | ✅              |             |
| Variable schema              |                 | ✅          |
| Nested/hierarchical data     |                 | ✅          |
| Rapid iteration on structure |                 | ✅          |
| High write throughput        |                 | ✅          |

### Why Resume in MongoDB?

| Reason                      | Explanation                                                           |
| --------------------------- | --------------------------------------------------------------------- |
| **Variable sections**       | Some users have 10 jobs, some have 1. Arrays handle this naturally.   |
| **Nested structure**        | Experience contains technologies array. MongoDB handles nesting well. |
| **Schema evolution**        | Adding "volunteer_experience" section doesn't require migration.      |
| **Read as single document** | Fetch entire resume in one query, no JOINs.                           |
| **Rich content**            | Can store formatted text, embedded media references easily.           |

### Why Activity Logs in MongoDB?

| Reason                 | Explanation                                                          |
| ---------------------- | -------------------------------------------------------------------- |
| **High write volume**  | Every page view, click, search = one document. MySQL would struggle. |
| **Variable metadata**  | "job_view" has different metadata than "search" or "application".    |
| **Time-series nature** | MongoDB has good time-series support.                                |
| **Analytics queries**  | Aggregation pipeline is powerful for analytics.                      |
| **No relationships**   | Logs don't need JOINs - they're standalone documents.                |

### Why NOT Put Everything in MongoDB?

| Data         | Why Keep in MySQL                                              |
| ------------ | -------------------------------------------------------------- |
| Users        | Need ACID for authentication, relationships to other tables    |
| Jobs         | Relationships to companies, applications, skills               |
| Applications | Transaction: create application + update job's applicant count |
| Companies    | Relationships, referential integrity                           |

**Rule of thumb:** If data has relationships or needs transactions, use SQL. If data is self-contained or variable, use MongoDB.

---

## For Whom

| Feature        | Primary User | Why They Need It                  |
| -------------- | ------------ | --------------------------------- |
| Resume Builder | Job Seeker   | Create compelling profile         |
| Resume Viewer  | Employer     | Evaluate candidates               |
| Activity Logs  | System/Admin | Analytics, debugging              |
| Saved Jobs     | Job Seeker   | Bookmark for later                |
| Saved Searches | Job Seeker   | Quick access to frequent searches |

---

## API Endpoints for MongoDB Features

```
# Resume APIs
GET    /api/resume/                 - Get my resume
POST   /api/resume/                 - Create resume
PATCH  /api/resume/                 - Update resume
POST   /api/resume/experience/      - Add experience entry
PATCH  /api/resume/experience/{id}/ - Update experience
DELETE /api/resume/experience/{id}/ - Delete experience
# Similar for education, skills, certifications, projects

# Saved Jobs APIs
GET    /api/saved-jobs/             - List saved jobs
POST   /api/saved-jobs/             - Save a job
DELETE /api/saved-jobs/{job_id}/    - Unsave a job

# Activity APIs (admin/analytics)
GET    /api/analytics/job/{id}/views/     - Job view statistics
GET    /api/analytics/user/activity/      - User activity summary
```

---

## Phase 3 Learning Outcomes

| Concept               | What You'll Learn                |
| --------------------- | -------------------------------- |
| MongoDB Basics        | Documents, collections, BSON     |
| PyMongo / Djongo      | Python MongoDB integration       |
| Schema Design         | When to embed vs reference       |
| Aggregation Pipeline  | Complex queries and analytics    |
| Multi-DB Architecture | Using SQL and NoSQL together     |
| Data Modeling         | Choosing right DB for right data |

---

# PHASE 4: REDIS INTEGRATION

## Duration: Week 7-8 (Days 31-40)

---

## What to Build

### 4.1 Caching Layer

**What to Cache:**
| Data | Cache Duration | Why Cache |
|------|---------------|-----------|
| Job listings (homepage) | 5 minutes | High traffic, expensive query |
| Company profiles | 15 minutes | Frequently viewed, rarely changes |
| Job details | 10 minutes | Popular jobs viewed thousands of times |
| User sessions | Until logout | Faster than DB lookups |
| Search results | 5 minutes | Expensive Elasticsearch queries |
| Skill/Location lists | 1 hour | Almost never changes |

### 4.2 Session Storage

**What to Store:**

- User session data
- JWT token blacklist
- "Remember me" tokens
- Email verification tokens
- Password reset tokens

### 4.3 Real-time Features

**Counters:**

- Job view counts
- Application counts per job
- Online user count
- Trending jobs (view velocity)

**Real-time Data:**

- "X users viewing this job"
- New application notifications
- Online status

### 4.4 Rate Limiting

**Limits to Implement:**
| Endpoint | Limit | Why |
|----------|-------|-----|
| Login | 5/minute | Prevent brute force |
| Registration | 3/hour per IP | Prevent spam accounts |
| Job application | 50/day | Prevent spam applications |
| Search | 30/minute | Prevent scraping |
| Password reset | 3/hour | Prevent email bombing |

### 4.5 Job Queues (Celery + Redis)

**Background Tasks:**
| Task | Trigger | Why Background |
|------|---------|----------------|
| Send email | Registration, application | Emails are slow |
| Generate PDF resume | User request | CPU intensive |
| Process bulk job import | Employer CSV upload | Can take minutes |
| Send job alerts | Scheduled (daily) | Batch operation |
| Clean expired data | Scheduled (nightly) | Maintenance |
| Index to Elasticsearch | Job created/updated | Keep search in sync |
| Calculate recommendations | Scheduled | Complex computation |

---

## Why Redis for These Features?

### Redis Data Structures & Use Cases

| Structure      | Use Case               | Example                                 |
| -------------- | ---------------------- | --------------------------------------- |
| **STRING**     | Simple cache           | `cache:job:123` → JSON of job           |
| **HASH**       | Object storage         | `user:123` → {name, email, role}        |
| **LIST**       | Queues, recent items   | `recent_views:user:123` → [job1, job2]  |
| **SET**        | Unique collections     | `online_users` → {user1, user2}         |
| **SORTED SET** | Rankings, leaderboards | `trending_jobs` → {job1: 100, job2: 80} |
| **TTL**        | Expiring data          | Auto-delete after X seconds             |

### Why Not Just Use Database?

| Operation            | MySQL           | Redis          |
| -------------------- | --------------- | -------------- |
| Read popular job     | 5-50ms          | 0.1-1ms        |
| Check rate limit     | 10ms + write    | 0.1ms          |
| Increment view count | 10ms (row lock) | 0.1ms (atomic) |
| Store session        | 10ms            | 0.5ms          |
| Pub/sub notification | Not supported   | Built-in       |

**Redis is 10-100x faster for simple operations.**

### Why Celery for Background Tasks?

| Without Celery                 | With Celery                |
| ------------------------------ | -------------------------- |
| User waits for email to send   | User gets instant response |
| Timeout on long operations     | Tasks run in background    |
| Server overloaded with compute | Workers handle heavy tasks |
| Failed task = lost forever     | Automatic retries          |
| No scheduling                  | Periodic tasks built-in    |

---

## For Whom

| Feature         | Who Benefits | How                      |
| --------------- | ------------ | ------------------------ |
| Caching         | All users    | Faster page loads        |
| Rate limiting   | Platform     | Protection from abuse    |
| Email queue     | Users        | Emails always delivered  |
| View counters   | Job seekers  | See job popularity       |
| Real-time count | Employers    | See engagement live      |
| Job alerts      | Job seekers  | Never miss relevant jobs |

---

## Phase 4 Learning Outcomes

| Concept             | What You'll Learn                         |
| ------------------- | ----------------------------------------- |
| Redis Data Types    | Strings, hashes, lists, sets, sorted sets |
| Caching Strategies  | Cache-aside, write-through, TTL           |
| Cache Invalidation  | When and how to invalidate                |
| Celery Architecture | Workers, brokers, result backends         |
| Task Queues         | Async tasks, retries, priorities          |
| Rate Limiting       | Token bucket, sliding window              |
| Real-time Patterns  | Pub/sub, counters, presence               |

---

# PHASE 5: ELASTICSEARCH INTEGRATION

## Duration: Week 9-10 (Days 41-50)

---

## What to Build

### 5.1 Job Search Index

**Indexed Fields:**

```
{
  "id": "uuid",
  "title": "Senior Python Developer",           # Full-text search
  "title_suggest": "Senior Python Developer",   # Autocomplete
  "description": "Looking for...",              # Full-text search
  "company_name": "TechCorp",                   # Filter + search
  "company_id": "uuid",                         # Filter
  "location": "Bangalore, India",               # Filter + search
  "location_geo": {"lat": 12.97, "lon": 77.59}, # Geo search
  "is_remote": true,                            # Filter
  "job_type": "full_time",                      # Filter
  "experience_level": "senior",                 # Filter
  "salary_min": 2000000,                        # Range filter
  "salary_max": 3000000,                        # Range filter
  "skills": ["python", "django", "postgresql"], # Filter + search
  "posted_at": "2024-01-15",                    # Sort, filter
  "is_active": true,                            # Filter
  "views_count": 1500,                          # Sort by popularity
  "applications_count": 45                      # Sort, display
}
```

### 5.2 Candidate Search Index

**Indexed Fields:**

```
{
  "id": "uuid",
  "name": "John Doe",
  "headline": "Senior Software Engineer",
  "summary": "10 years experience...",
  "skills": [
    {"name": "python", "level": "expert", "years": 8}
  ],
  "experience_years": 10,
  "current_location": "Bangalore",
  "willing_to_relocate": true,
  "expected_salary": 2500000,
  "is_open_to_work": true,
  "last_active": "2024-01-15"
}
```

### 5.3 Search Features

**Job Search Features:**
| Feature | Example | Implementation |
|---------|---------|----------------|
| Full-text search | "python developer" | Multi-match on title, description, skills |
| Filters | job_type=full_time | Term filter |
| Range filters | salary_min=50000 | Range query |
| Location search | "jobs in Bangalore" | Term filter or geo_distance |
| Remote filter | is_remote=true | Boolean filter |
| Skills filter | skills=python,django | Terms filter (match any) |
| Sorting | sort=posted_at:desc | Sort clause |
| Faceted search | Show counts per category | Aggregations |
| Autocomplete | "pyt" → "python developer" | Completion suggester |
| Did you mean? | "pythn" → "Did you mean python?" | Phrase suggester |
| Similar jobs | "Jobs like this" | More-like-this query |

**Candidate Search Features:**
| Feature | Example | Implementation |
|---------|---------|----------------|
| Skills match | "candidates with Python AND Django" | Bool query with must |
| Experience filter | "5+ years experience" | Range query |
| Location filter | "in Bangalore or willing to relocate" | Bool with should |
| Availability | "open to work only" | Term filter |
| Recent activity | "active in last 30 days" | Range on last_active |
| Salary filter | "expected salary < 25L" | Range query |

---

## Why Elasticsearch?

### MySQL vs Elasticsearch for Search

| MySQL LIKE Query              | Elasticsearch                    |
| ----------------------------- | -------------------------------- |
| `WHERE title LIKE '%python%'` | Full-text search with relevance  |
| No relevance scoring          | Best matches first               |
| Slow on large datasets        | Built for search, very fast      |
| No fuzzy matching             | Handles typos "pythn" → "python" |
| No synonyms                   | "developer" = "engineer"         |
| Single-column search          | Search across multiple fields    |
| No autocomplete               | Built-in suggesters              |
| No facets/aggregations        | Count jobs per category          |

### When to Use What?

| Use Case                    | Solution                                      |
| --------------------------- | --------------------------------------------- |
| Get job by ID               | MySQL (primary key lookup)                    |
| Get user's applications     | MySQL (foreign key query)                     |
| Search jobs by keywords     | Elasticsearch                                 |
| Filter jobs by salary range | Can use either, ES better for complex filters |
| Autocomplete job titles     | Elasticsearch                                 |
| "More jobs like this"       | Elasticsearch                                 |
| Full-text search + filters  | Elasticsearch                                 |

### How Data Stays in Sync?

```
User creates job
       │
       ▼
┌─────────────────┐
│ Save to MySQL   │  (Source of truth)
└─────────────────┘
       │
       ▼
┌─────────────────┐
│ Celery Task     │  (Async, doesn't slow down request)
└─────────────────┘
       │
       ▼
┌─────────────────┐
│ Index to ES     │  (Search copy)
└─────────────────┘
```

**MySQL is always the source of truth. Elasticsearch is a search-optimized copy.**

---

## For Whom

| Feature          | Who Benefits | Why                              |
| ---------------- | ------------ | -------------------------------- |
| Job search       | Job seekers  | Find relevant jobs quickly       |
| Autocomplete     | Job seekers  | Faster search experience         |
| Faceted search   | Job seekers  | Understand job market            |
| Candidate search | Employers    | Find right candidates            |
| Skill matching   | Employers    | Match requirements to candidates |
| Similar jobs     | Job seekers  | Discover more opportunities      |

---

## Phase 5 Learning Outcomes

| Concept                    | What You'll Learn                |
| -------------------------- | -------------------------------- |
| Elasticsearch Architecture | Nodes, shards, indices           |
| Index Mapping              | Defining document structure      |
| Full-text Search           | Analyzers, tokenizers            |
| Query DSL                  | Bool, match, range, term queries |
| Aggregations               | Facets, statistics               |
| Relevance Scoring          | How ES ranks results             |
| Suggesters                 | Autocomplete, did-you-mean       |
| Data Sync                  | Keeping MySQL and ES in sync     |

---

# PHASE 6: REACT + TYPESCRIPT FRONTEND

## Duration: Week 11-14 (Days 51-70)

---

## What to Build

### 6.1 Core Pages

**Public Pages:**
| Page | Purpose | Key Components |
|------|---------|----------------|
| Home | Landing page | Hero, featured jobs, search bar |
| Job Listing | Browse/search jobs | Filters, job cards, pagination |
| Job Details | View single job | Job info, company info, apply button |
| Company Page | Company profile | About, jobs at company |
| Login | Authentication | Form, social login buttons |
| Register | Create account | Form with role selection |

**Job Seeker Pages:**
| Page | Purpose | Key Components |
|------|---------|----------------|
| Dashboard | Overview | Stats, recent applications, saved jobs |
| My Applications | Track applications | Status filters, application cards |
| My Profile | Manage profile | Form, completion progress |
| Resume Builder | Create resume | Multi-section form |
| Saved Jobs | Bookmarked jobs | Job cards, remove button |
| Job Alerts | Manage alerts | Saved searches, toggle notifications |
| Settings | Account settings | Password, notifications, privacy |

**Employer Pages:**
| Page | Purpose | Key Components |
|------|---------|----------------|
| Dashboard | Overview | Stats, recent applications, job performance |
| My Company | Company profile | Form, logo upload |
| Post Job | Create job | Multi-step form |
| My Jobs | Manage jobs | Job list, toggle active, edit, delete |
| Applications | Review applicants | Filters, applicant cards, status change |
| Candidate Search | Find candidates | Search, filters, candidate cards |

### 6.2 Key Components

**Layout Components:**

- Navbar (with auth state)
- Footer
- Sidebar (for dashboards)
- Page wrapper

**Reusable Components:**

- Button (variants: primary, secondary, outline)
- Input (text, email, password, textarea)
- Select (single, multi)
- Checkbox, Radio
- Modal
- Toast/Notification
- Card
- Badge
- Pagination
- Loading spinner
- Empty state
- Error boundary

**Feature Components:**

- JobCard
- CompanyCard
- ApplicationCard
- CandidateCard
- SearchBar
- FilterSidebar
- FileUpload
- RichTextEditor

### 6.3 State Management with Redux Toolkit

**Store Structure:**

```
store/
├── auth/           # Authentication state
│   ├── user
│   ├── tokens
│   ├── isAuthenticated
│   └── isLoading
├── jobs/           # Job-related state
│   ├── list
│   ├── selectedJob
│   ├── filters
│   ├── pagination
│   └── isLoading
├── applications/   # Application state
│   ├── list
│   ├── filters
│   └── isLoading
├── profile/        # User profile state
│   ├── data
│   ├── completionPercentage
│   └── isLoading
└── ui/             # UI state
    ├── sidebarOpen
    ├── theme
    └── notifications
```

---

## Why React + TypeScript?

### JavaScript vs TypeScript

| JavaScript                         | TypeScript              |
| ---------------------------------- | ----------------------- |
| Runtime errors                     | Compile-time errors     |
| No autocomplete for custom objects | Full autocomplete       |
| "undefined is not a function"      | Caught before running   |
| Refactoring is scary               | Refactoring is safe     |
| Documentation in comments          | Types ARE documentation |

### Example: Why TypeScript Saves You

```typescript
// Without TypeScript - bug found at runtime
function processJob(job) {
  return job.titel; // Typo! Found when user reports bug
}

// With TypeScript - bug found immediately
interface Job {
  title: string;
  company: string;
}

function processJob(job: Job) {
  return job.titel; // ERROR: Property 'titel' does not exist
}
```

### Why Redux Toolkit?

| Without Redux                                     | With Redux                            |
| ------------------------------------------------- | ------------------------------------- |
| Prop drilling (pass data through many components) | Global state, access anywhere         |
| State scattered across components                 | Single source of truth                |
| Complex state updates                             | Predictable state updates             |
| Hard to debug                                     | Redux DevTools, time-travel debugging |
| Duplicate API calls                               | Centralized data fetching             |

**Redux Toolkit specifically:**

- Less boilerplate than classic Redux
- Built-in Immer (mutate state safely)
- createAsyncThunk for API calls
- RTK Query for data fetching (optional)

---

## For Whom

| Feature              | Who Uses It | Why                     |
| -------------------- | ----------- | ----------------------- |
| Job search           | Job seekers | Find opportunities      |
| Job details          | Job seekers | Decide whether to apply |
| Application tracking | Job seekers | Know where they stand   |
| Resume builder       | Job seekers | Professional profile    |
| Job posting          | Employers   | Reach candidates        |
| Application review   | Employers   | Evaluate candidates     |
| Candidate search     | Employers   | Proactive recruiting    |

---

## Phase 6 Learning Outcomes

| Concept               | What You'll Learn                   |
| --------------------- | ----------------------------------- |
| React Fundamentals    | Components, props, state, hooks     |
| TypeScript with React | Types, interfaces, generics         |
| React Router          | Navigation, protected routes        |
| Redux Toolkit         | Store, slices, thunks               |
| API Integration       | Axios, interceptors, error handling |
| Form Handling         | Controlled inputs, validation       |
| Responsive Design     | Mobile-first, breakpoints           |
| Component Patterns    | Composition, render props, HOCs     |

---

# PHASE 7: DOCKER & DEPLOYMENT

## Duration: Week 15-18 (Days 71-90)

---

## What to Build

### 7.1 Docker Setup

**Containers to Create:**
| Container | Image | Purpose |
|-----------|-------|---------|
| backend | Custom (Python) | Django + DRF |
| frontend | Custom (Node → Nginx) | React build served by Nginx |
| mysql | mysql:8.0 | Primary database |
| mongodb | mongo:6.0 | Document storage |
| redis | redis:7-alpine | Caching + queues |
| elasticsearch | elasticsearch:8.10 | Search |
| celery-worker | Same as backend | Background tasks |
| celery-beat | Same as backend | Scheduled tasks |
| nginx | nginx:alpine | Reverse proxy |

### 7.2 Docker Compose Services

**Development compose:**

- All services run locally
- Hot reload for backend and frontend
- Volumes for data persistence

**Production compose:**

- Optimized images
- Health checks
- Resource limits
- Logging
- Secrets management

### 7.3 Deployment Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Internet                             │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Cloudflare (CDN + DNS)                    │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
┌─────────────────────────┐     ┌─────────────────────────┐
│    Frontend (Vercel)     │     │   Backend (Railway)     │
│    React Static Build    │     │   Django + Gunicorn     │
└─────────────────────────┘     └─────────────────────────┘
                                              │
              ┌───────────────┬───────────────┼───────────────┐
              ▼               ▼               ▼               ▼
        ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
        │  MySQL   │   │ MongoDB  │   │  Redis   │   │   ES     │
        │(Planet   │   │ (Atlas)  │   │(Upstash) │   │(Elastic  │
        │ Scale)   │   │          │   │          │   │ Cloud)   │
        └──────────┘   └──────────┘   └──────────┘   └──────────┘
```

### 7.4 Deployment Platforms

**Free Tier Options:**
| Service | Platform | Free Tier |
|---------|----------|-----------|
| Frontend | Vercel | Unlimited for hobby |
| Frontend | Netlify | 100GB bandwidth/month |
| Backend | Railway | $5 credit/month |
| Backend | Render | 750 hours/month |
| MySQL | PlanetScale | 5GB storage |
| MongoDB | Atlas | 512MB storage |
| Redis | Upstash | 10K commands/day |
| Elasticsearch | Bonsai.io | 125MB |

---

## Why Docker?

### Without Docker vs With Docker

| Without Docker                             | With Docker               |
| ------------------------------------------ | ------------------------- |
| "Works on my machine"                      | Works everywhere          |
| Install Python, Node, MySQL, etc. manually | `docker-compose up`       |
| Version conflicts                          | Isolated environments     |
| Complex setup instructions                 | Reproducible builds       |
| Different dev/prod environments            | Same container everywhere |

### Why Multiple Containers?

| Single Container                | Multiple Containers      |
| ------------------------------- | ------------------------ |
| One failure kills everything    | Isolated failures        |
| Can't scale parts independently | Scale what needs scaling |
| Resource contention             | Dedicated resources      |
| Complex debugging               | Clear boundaries         |

### Why Nginx in Front?

| Direct to Django                      | With Nginx                       |
| ------------------------------------- | -------------------------------- |
| Serve static files with Django (slow) | Nginx serves static files (fast) |
| No SSL termination                    | Easy SSL setup                   |
| No load balancing                     | Built-in load balancing          |
| No caching                            | Response caching                 |
| Expose Django directly                | Hide Django, security            |

---

## For Whom

| Feature      | Who Benefits | How                          |
| ------------ | ------------ | ---------------------------- |
| Docker setup | Developers   | Easy onboarding              |
| Docker setup | DevOps       | Consistent deployments       |
| CI/CD        | Team         | Automated testing/deployment |
| Monitoring   | DevOps       | Know when things break       |
| Deployed app | You          | Show to interviewers         |
| Deployed app | Users        | Actually use the product     |

---

## Phase 7 Learning Outcomes

| Concept            | What You'll Learn                 |
| ------------------ | --------------------------------- |
| Dockerfile         | Multi-stage builds, optimization  |
| Docker Compose     | Multi-container orchestration     |
| Networking         | Container communication           |
| Volumes            | Data persistence                  |
| Environment Config | Secrets, env variables            |
| CI/CD              | GitHub Actions, automated deploys |
| Cloud Platforms    | PaaS deployment                   |
| Monitoring         | Logs, health checks               |

---

# PHASE 8: TESTING & POLISH

## Duration: Week 19-20 (Days 91-100)

---

## What to Build

### 8.1 Backend Tests

**Test Types:**
| Type | What It Tests | Tools |
|------|---------------|-------|
| Unit Tests | Individual functions/methods | pytest |
| Integration Tests | API endpoints | pytest + DRF test client |
| Model Tests | Database operations | pytest-django |

**What to Test:**

```
tests/
├── test_models.py          # Model creation, validation
├── test_serializers.py     # Serialization, validation
├── test_views.py           # API endpoints
├── test_permissions.py     # Authorization
├── test_authentication.py  # Login, register, tokens
└── test_services.py        # Business logic
```

**Critical Tests:**
| Test | Why Critical |
|------|--------------|
| User registration | Must work, must validate |
| Login/Auth | Security critical |
| Job creation | Core feature |
| Application submission | Core feature |
| Permission checks | Security critical |
| Payment processing | If applicable, most critical |

### 8.2 Frontend Tests

**Test Types:**
| Type | What It Tests | Tools |
|------|---------------|-------|
| Unit Tests | Components, utilities | Jest + React Testing Library |
| Integration Tests | Component interactions | React Testing Library |
| E2E Tests | Full user flows | Cypress or Playwright |

**What to Test:**

```
__tests__/
├── components/
│   ├── Button.test.tsx
│   ├── JobCard.test.tsx
│   └── ...
├── pages/
│   ├── Login.test.tsx
│   └── ...
├── hooks/
│   └── useAuth.test.ts
└── utils/
    └── formatters.test.ts
```

### 8.3 Documentation

**What to Document:**
| Document | Purpose | Audience |
|----------|---------|----------|
| README.md | Project overview, setup | Developers, recruiters |
| API Documentation | Endpoint reference | Frontend devs, API consumers |
| Architecture Doc | System design | Senior devs, architects |
| Contributing Guide | How to contribute | Open source contributors |

**API Documentation (Swagger/OpenAPI):**

- Install `drf-spectacular`
- Auto-generates from DRF views
- Interactive testing UI
- Export OpenAPI spec

### 8.4 Final Polish

**Performance:**

- [ ] Database query optimization (N+1 queries)
- [ ] Add database indexes
- [ ] Enable caching for frequent queries
- [ ] Optimize images (compression, lazy loading)
- [ ] Enable gzip compression
- [ ] Add CDN for static assets

**Security:**

- [ ] HTTPS everywhere
- [ ] CORS properly configured
- [ ] Rate limiting on all endpoints
- [ ] Input validation on all inputs
- [ ] SQL injection prevention (ORM handles this)
- [ ] XSS prevention (React handles this)
- [ ] CSRF protection
- [ ] Secure headers (CSP, HSTS)
- [ ] Secrets in environment variables

**UX:**

- [ ] Loading states for all async operations
- [ ] Error messages are user-friendly
- [ ] Form validation shows clear errors
- [ ] Mobile responsive
- [ ] Keyboard navigation works
- [ ] Accessibility basics (alt tags, labels)

---

## Why Testing Matters

### Without Tests vs With Tests

| Without Tests         | With Tests                |
| --------------------- | ------------------------- |
| "I think it works"    | "I know it works"         |
| Fear of refactoring   | Confident refactoring     |
| Bugs found by users   | Bugs found by CI          |
| Manual testing (slow) | Automated testing (fast)  |
| Regression bugs       | Regression caught         |
| Hard to onboard devs  | Tests show how code works |

### Testing Pyramid

```
        ╱╲
       ╱  ╲
      ╱ E2E╲        Few, slow, expensive
     ╱──────╲
    ╱        ╲
   ╱Integration╲    More, medium speed
  ╱────────────╲
 ╱              ╲
╱  Unit Tests    ╲  Many, fast, cheap
╱──────────────────╲
```

### What Makes You Interview-Ready?

| Without This         | Why It Matters                     |
| -------------------- | ---------------------------------- |
| No tests             | Shows you don't care about quality |
| No documentation     | Shows you can't communicate        |
| No error handling    | Shows inexperience                 |
| No responsive design | Shows you ignore users             |
| Security holes       | Shows you're dangerous             |

---

## Phase 8 Learning Outcomes

| Concept       | What You'll Learn           |
| ------------- | --------------------------- |
| pytest        | Python testing framework    |
| Test Fixtures | Reusable test data          |
| Mocking       | Isolating code for testing  |
| Coverage      | Measuring test completeness |
| Jest/RTL      | React testing               |
| E2E Testing   | Full flow testing           |
| API Docs      | OpenAPI/Swagger             |
| Code Review   | Quality practices           |

---

# FINAL PROJECT SUMMARY

## Complete Feature List

### Authentication & Users

- [x] Email-based registration
- [x] JWT authentication
- [x] Role-based access (job seeker, employer, admin)
- [x] Email verification
- [x] Password reset
- [x] Profile management

### Job Seeker Features

- [x] Browse and search jobs
- [x] Advanced filters (location, salary, skills, job type)
- [x] Save jobs for later
- [x] Apply to jobs with cover letter
- [x] Track application status
- [x] Build resume
- [x] Set job alerts
- [x] View similar jobs

### Employer Features

- [x] Create company profile
- [x] Post job listings
- [x] Manage job posts (edit, close, reopen)
- [x] Review applications
- [x] Search candidates
- [x] Contact candidates
- [x] Application status management

### Search & Discovery

- [x] Full-text job search
- [x] Autocomplete suggestions
- [x] Faceted search (counts per filter)
- [x] Similar jobs recommendations
- [x] Candidate search (for employers)

### Platform Features

- [x] Real-time notifications
- [x] Email notifications
- [x] View counts and analytics
- [x] Trending jobs
- [x] Rate limiting

### Technical Achievements

- [x] Multi-database architecture (MySQL, MongoDB, Redis, ES)
- [x] Background job processing (Celery)
- [x] Caching layer (Redis)
- [x] Full-text search (Elasticsearch)
- [x] Docker containerization
- [x] CI/CD pipeline
- [x] Comprehensive test suite
- [x] API documentation

---

## Technologies Used

| Category           | Technology         | Why                                   |
| ------------------ | ------------------ | ------------------------------------- |
| Backend Framework  | Django + DRF       | Industry standard, batteries included |
| Frontend Framework | React + TypeScript | Type safety, large ecosystem          |
| State Management   | Redux Toolkit      | Predictable state, DevTools           |
| Primary Database   | MySQL              | ACID, relationships, proven           |
| Document Database  | MongoDB            | Flexible schemas, nested data         |
| Cache              | Redis              | Speed, data structures                |
| Search             | Elasticsearch      | Full-text search, relevance           |
| Task Queue         | Celery             | Background processing                 |
| Containerization   | Docker             | Consistent environments               |
| CI/CD              | GitHub Actions     | Automated testing/deploy              |

---

## Interview Talking Points

When discussing this project in interviews:

| Topic               | What to Highlight                                                                                                  |
| ------------------- | ------------------------------------------------------------------------------------------------------------------ |
| **Architecture**    | "I chose a multi-database approach because different data has different needs"                                     |
| **Database Design** | "Users and jobs are relational, so MySQL. Resumes have variable schemas, so MongoDB."                              |
| **Search**          | "MySQL LIKE queries don't scale. Elasticsearch gives us relevance scoring, typo tolerance, and sub-second search." |
| **Caching**         | "Popular job listings are cached in Redis to reduce database load by 90%."                                         |
| **Background Jobs** | "Emails and search indexing happen asynchronously so users don't wait."                                            |
| **Security**        | "JWT auth with refresh tokens, rate limiting, input validation, parameterized queries."                            |
| **Testing**         | "80%+ coverage with unit and integration tests. CI blocks merges if tests fail."                                   |
| **DevOps**          | "Docker for consistent environments, GitHub Actions for CI/CD, deployed on Railway + Vercel."                      |

---

## Next Steps After Completion

Once you've built this project, consider adding:

| Feature                          | What You'll Learn                 |
| -------------------------------- | --------------------------------- |
| Social auth (Google, LinkedIn)   | OAuth 2.0                         |
| Video interviews                 | WebRTC                            |
| Chat/messaging                   | WebSockets                        |
| Payment (premium listings)       | Stripe integration                |
| Mobile app                       | React Native                      |
| Admin dashboard                  | Analytics, charts                 |
| Machine learning recommendations | Basic ML, collaborative filtering |
| Multi-tenant architecture        | SaaS patterns                     |

---

**Congratulations!** By completing this project, you'll have a comprehensive understanding of full-stack development with modern technologies. This isn't just a tutorial project - it's a portfolio piece that demonstrates real-world skills.

Good luck with your learning journey!
