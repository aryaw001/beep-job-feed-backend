# What I Found and Changed

1. Some genuine fresher opportunities were missing because the system was reading experience ranges incorrectly. For example, jobs asking for 0–2 or 1–3 years were not being recognised properly.
2. City names and duplicate job listings were also being checked in a way that treated capital and small letters differently.
3. I corrected the experience checking so that eligible fresher jobs are included in the feed.
4. I improved city matching so that different spellings and letter cases do not cause problems.
5. I also improved duplicate checking so that the same job is not listed multiple times just because its link contains extra tracking information.
6. I added a search feature that lets users find jobs by city and job title.
7. I added a simple API so that the job listings can be requested and viewed in a structured format, with the newest jobs appearing first.
8. I kept the original project structure and function names, and did not make any changes to the provided tests.
9. I avoided adding unnecessary databases or external services because they were not needed for this task.
10. My main aim was to fix the existing problems while keeping the project simple, reliable and easy to maintain.