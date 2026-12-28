# Reportly

A work-in-progress app that generates daily reports — starting with currency exchange rates — with the heavy work done in the background by Celery.

**Status: actively being built.** The backend is the current focus; the mobile app is being added to gradually. Structure and APIs will change.

## How it works

1. A report is requested for today.
2. A Celery worker fetches the data and stores a snapshot for that day.
3. The API serves today's snapshot, and the mobile app displays it.

## Structure

- `backend/` — Django + DRF API, Celery worker, Redis as broker.
- `mobile/` — Expo / React Native app.

## Running the backend

    cd backend
    docker compose up

## Stack

Django 6.1, DRF, Celery, Redis, SQLite for development, Expo + React Native + TypeScript.

## In progress

- A beat schedule so the daily report is generated automatically, not only on request.
- The mobile screen that shows today's report.
- More report types beyond currency rates.
