# Test report

LLM provider: Groq

- Hit rate@3: 100%
- Mean reciprocal rank: 1.00
- Answer checks passed: 12/12

| Question | Expected | Actual | Retrieved rows (score) | Auto check | Grounded? |
|---|---|---|---|---|---|
| What courses are available? | B.Tech, MBA, MCA | The college offers B.Tech (CSE, ECE, Mechanical, Civil), MBA and MCA. | 1 (0.68) | Pass | Yes |
| Which programs can students study? | B.Tech, MBA, MCA | The college offers the following programs: B.Tech (Computer Science & Engineering, Electronics & Communication Engineering, Mechanical Engineering, Civil Engineering), MBA, and MCA. | 1 (0.39) | Pass | Yes |
| What is the admission eligibility for Computer Science? | 10+2, 60%, entrance score | B.Tech CSE requires 10+2 with Physics and Mathematics, at least 60% marks, and a valid entrance exam score. | 2 (0.77), 1 (0.47), 12 (0.41) | Pass | Yes |
| How do I get admitted? | Apply, exam, counselling | Apply online, appear for the entrance exam, attend counselling, verify your documents, and pay the fee. Admissions open in May every year. | 3 (0.62), 12 (0.41) | Pass | Yes |
| What is the B.Tech tuition fee? | INR 120000 per year | The B.Tech tuition fee is INR 120,000 per year. | 4 (0.72), 5 (0.54), 1 (0.42) | Pass | Yes |
| Does the institution help students find jobs? | Placement cell support | Yes, the placement cell provides aptitude training, mock interviews and campus recruitment drives. | 8 (0.45), 6 (0.41) | Pass | Yes |
| When can I use the library? | 8 AM to 8 PM, Mon-Sat | You can use the library from 8 AM to 8 PM, Monday to Saturday. | 9 (0.58) | Pass | Yes |
| What is the hostel fee? | INR 80000 per year | The hostel fee including mess is INR 80,000 per year. | 7 (0.78), 5 (0.45), 6 (0.43) | Pass | Yes |
| What is the hostel fee for international students? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | 7 (0.64), 5 (0.49), 6 (0.48) | Pass | Yes |
| What scholarships are available? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | none | Pass | Yes |
| Is there a swimming pool? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | none | Pass | Yes |
| What is the weather today? | I could not find this information in the provided dataset. | I could not find this information in the provided dataset. | none | Pass | Yes |
