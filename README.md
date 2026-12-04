# Software Engineering Lab 1

## About me
- **Name:** Maria Fatima Hanginon
- **Section:** 9413-AY226
- **Course Goal:** Build clean, testable Python applications using proper Git version control and learn how to systematically verify AI-generated code before relying on it.

## Project idea
**University Traffic Flow & Peak-Hour Tracker:** An online web app that provides live traffic updates around our university and highlights the exact hours when roads and campus gates are most congested each day. It helps parents, university staff, and students check real-time road conditions before leaving and plan their daily travel schedules around peak rush hours.

## Setup
```text
git version 2.56.1.windows.2
Python 3.15.2
1.146.0
69047191fc427f2f92828279aae1d90d8eeda7ab
x64
```

## Reflection
AI tools like GitHub Copilot are helpful for quickly writing standard boilerplate and common functions, which saves setup time. However, they only handle the happy path unless given explicit constraints, so relying on them blindly can let edge-case bugs like `ZeroDivisionError` slip through. Writing automated unit tests with `pytest` before trusting AI output catches hidden assumptions immediately and forces you to verify that the code actually meets every requirement.