# Repo Architecture Decision

## Decision

Use **two public surfaces**, not one giant mixed repo and not many tiny repos.

1. Website/book repo: public site, book pages, downloadable resources, Studio enquiry path.
2. `ai-for-the-people-starter-kit`: hands-on learner workspace, templates, example projects, and optional Hermes skill pack.

## Why not put everything in the website repo?

A new user wants a clean public site. They do not want to clone a web app just to learn AI. The website should answer: "What is this and where do I start?"

The starter kit should answer: "What do I copy, run, edit, and practice?"

## Why not create many repos?

New users get lost when they see too many repos:

- book repo;
- prompt repo;
- templates repo;
- Hermes skills repo;
- examples repo;
- curriculum repo.

That is expert organization, not beginner experience.

## Split rule for later

Keep this repo as the public beginner-to-professional kit until one folder becomes independently valuable enough to deserve its own repo.

Possible later splits:

- `ai-for-the-people-hermes-skills` if Hermes users become a real audience.
- `ai-for-the-people-examples` if example projects grow large.
- `ai-for-the-people-instructor-kit` if workshops/classes need facilitator material.

Do not split before real user friction proves it.
