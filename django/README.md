# Task 3: Schema Mapping and DCYN Validation

This package implements a deterministic student-onboarding schema with a Django model, Django REST Framework serializer, binary DCYN decisions, and tests.

The source JSON and definition of DCYN are absent from the brief. The controlled assumption is that DCYN produces exactly `YES` or `NO`; see `docs/schema-mapping.md`.

Run `python -m pip install -r requirements.txt`, then `python manage.py test`.

The SQLite settings are for validation demonstrations only. Production secrets and database settings must come from a managed secret service.
