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

1. **What did the AI get right, and what did it get wrong or leave out?**

Copilot gave me an average function using sum (grades)/len (grades). It worked for the first two tests but it crashed eventually on an empty list ([ ]) with a ZeroDivisionError.

2. **Why should you write tests before trusting AI-generated code?**

The AI-generated code seemed correct but it still contains errors. I run my pytest test first and then the empty list test immediately found the problem. This reminds me to test different inputs instead of straightly assuming the code will just always work.

3. **Why does it matter that your commits show your real name and email?**

It's a marking and proof that the work in my repo actually belongs to me. My professor and teammates can see who made each change through GitHub.