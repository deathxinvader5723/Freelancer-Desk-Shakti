# Database structure

The database is named `freelancer_desk_db001`. Its creation script is available in [`database_schema.sql`](../database_schema.sql).

## Tables

| Table | Purpose |
|---|---|
| `clients` | Stores client details such as name, company, email, and phone. |
| `projects` | Stores project details and links each project to a client. |
| `payments` | Stores payment entries linked to projects. |
| `skills` | Stores the skills that can be associated with projects. |
| `projects_skills` | Junction table connecting projects and skills. |

## Relationships

- One client can be associated with multiple projects. Each project references a client through `projects.client_id`.
- A project can have multiple payment records. Each payment references a project through `payments.project_id`.
- Projects and skills have a many-to-many relationship, implemented by `projects_skills`.
- The `projects_skills` foreign keys use `ON DELETE CASCADE`, so corresponding junction rows are removed when a linked project or skill is deleted.

The schema defines primary keys, foreign keys, and selected `NOT NULL`, `UNIQUE`, and `CHECK` constraints. Refer to the SQL file for the exact definitions.
