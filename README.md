# Data engineering labs

Weekly data engineering activities from CS 510 Data Engineering at Portland State, Spring 2025. Each folder is one step of a data pipeline, done as a small, separate exercise. My own work, except `ProjectAssignment1-TechRevisions/`, which is from the team project.

The team's full pipeline lives in [trimet-bus-data-pipeline](https://github.com/sim-samm/trimet-bus-data-pipeline).

## What's in it
| Folder | What it does |
|---|---|
| `DataGathering/` | Pulling data from web APIs and pages: a weather lookup for Portland, Beautiful Soup scraping, a REST API activity |
| `DataTransport/` | Fetching bus GPS data and sending it through Google Cloud Pub/Sub (publisher, subscriber, timing test) |
| `DataValidation/` | Checking a dataset with assertions: existence, limits and other rules |
| `DataTransformation/` | Picking columns and building timestamps with pandas |
| `DataIntegration/` | Joining two datasets by US state and plotting the correlations |
| `DataStorage/` | Loading Census ACS data into PostgreSQL with INSERTs |
| `DataSynthesis/` | Generating synthetic employee data |
| `DetectBias/` | Looking for bias in a dataset |
| `ProjectAssignment1-TechRevisions/` | An early Pub/Sub publisher and subscriber from the team project |

## Stack
- Python, pandas, seaborn and matplotlib
- Jupyter notebooks
- Google Cloud Pub/Sub
- PostgreSQL (psycopg2)

## Running it
Each folder has its own `requirements.txt`. The bus data source is a course server, shown as `BUS-DATA-API-HOST`. The database password is read from the `DBPWD` environment variable.
