# Contemporary Programming Project
The University of Technology Jamaica 

Contemporary Programming  (CNS1001) 

Final Programming Project (Project 2)

Faculty: Faculty of Engineering, Networking and Computing 

School of Computing and Information Technology (SCIT)

Lecturer: Mr. Wayne Thompson

Date: December 4, 2026

## Project Title: The CareBridge System

## Student Information

 Students: Raeann Reynolds, Demario Leslie, Stephan O Atkinson, Leighton Laidlaw

 ID# 2501909, 2610121, 2609467, 2602950

## Problem Statement and Description

### Problem Definition 

Everyone on earth is affected by healthcare. Whether it be related to getting access to it, the quality of it and/or the cost of it. Though unsurprisingly, certain groups (arguably) experience a more heightened impact or severe disparities. Some of these groups include Uninsured and Low-income individuals, Racial and Ethnic Minorities, Rural and Geographically Isolated Populations, Older Adults and People with Disabilities, etc (Kaiser Family Foundation, 2026). Within Jamaica, almost the entire population is affected by the public and private healthcare systems. The Uninsured Majority, which is over 70 percent of Jamaicans, do not have insurance and have to rely on public hospitals. More times than less, these hospitals do not have enough equipment to meet the demands of its citizens. According to Crider (2023), “Many Jamaicans do not have insurance due to inflated premiums rendering insurance inaccessible. Even those who have it are discouraged from exceeding the lifetime maximum benefit. As a result, the poor insurance or lack thereof, many reserve medical attention for emergencies”. Apart from the uninsured majority of Jamaicans, citizens with Non-Communicable Diseases (NCDS), The Elderly and Infirm, Persons living with Disabilities and Rural and Disaster Affected Communities are also affected by the Healthcare system within Jamaica. Of course, Health-care workers are also affected in several ways. Severe workforce shortages, burn-out, heavy workloads, and high rates of out-migration are several issues that directly affect medical professionals within the Jamaica health-care system (Embassy of Jamaica, 2025). That is where patient monitoring comes in. Patient monitoring is a cornerstone of modern healthcare, enabling the continuous assessment of critical physiological parameters. Whether in hospitals, outpatient clinics, or home care, patient monitoring provides data that helps medical professionals make informed decisions and ensure patient safety. Patient monitoring works as a solution/ provides Enhanced Patient Safety, Better Treatment Decisions, Early Detection of Non-Communicable Disease, Resource Optimization, etc. Unfortunately, there exists gaps and issues within Patient Monitoring. Some of these gaps include alarm fatigue and non- actionable alerts, as according to Lewandoska, Miklas,Wujtewicz (2026), “Up to 80–99% of hospital monitor alarms are non-actionable (does not require clinical intervention) or false which can result in health-care workers getting sensory overload and other aggravating issues”; And hardware degradation,  which poses an issue as mechanical, placement of, and environmental errors frequently degrade device/machine monitoring quality.

### Problem Solution Proposal

The persistent gaps in patient monitoring does more than just strain a hospital's workflow—they can put lives at risk. Addressing them requires moving beyond incremental tweaks and reimagining how technology supports both the bedside and the nursing station, setting the stage for our solution. Our solution must simultaneously safeguard the patient and lighten the cognitive load on healthcare staff. With that in mind, our solution is a patient monitoring web and mobile platform. It is a modular, device-agnostic, health system that helps to combat the concerns and issues within patient monitoring, especially remote patient monitoring as in-hospital patients would have nurses and other healthcare workers who could more easily spot when a patient’s reading is in the ‘red zone’. Our solution acts as a central hub that supports patient monitoring. Routine Data (Non-Urgent) which is data that is collected regularly as part of the day-to-day operations (such as a patient's weight, blood pressure, or heart rate readings) would be manually entered and then saved on the system. A doctor could then review these readings and decide if the patient is fine or should urgently schedule a visit or go to their nearest hospital/healthcare clinic. for Urgent Data such as if a reading crosses a safe threshold (for example, dangerously high blood pressure), the system would flag the reading as urgent and send an alert (message) to the patient and the healthcare provider's web dashboard and mobile app so they can intervene promptly.

## Programming Concepts Used

Conditional statements: Use if, elif and else to make decisions, including checking user roles and identyfing patient readings outside configured (vital) limits

Lists: Store the patients vital sign readings during the current program session

Dictionaries: Store the user information and the different details associated with each user

Functions: Separate tasks into reusable sections, such as register_user(), add_reading() and login_user()

Loops: Use while loops for menus and input validation, and for loops to display patient information and readings

Input and Output: Uses input() to collect information and print() to display different menus, results and alerts

Exception Handling: Uses try and accept to handle invalid numeric input

String Handling: Use methods such as .strip(), .lower(), .upper(), and .zfill() to process input and generate IDs

Global Variables: Maintain he next patient and Doctor ID numbers while the program is running


## How to Run the Program

1. Install Python 3 and open the project in your python editor (like pycharm)
2. Save the Source Code as 'CNS1001_Project2_Group9_project.py'
4. Select an option from the Welcome Menu
5. Register as a Patient or a Doctor
6. Follow the Prompt to enter their information and test the avialable functions

Python version: 3 (I think)

## Sample Inputs and Outputs

 1. Patient Registration
   
* First Name: Bob
* Last Name: Marley
* Monitoring Type: Remote
* Age: 30
* Gender: Male
* Height: 187

Expected Output:
Patient registered successfully
Your CareBridge ID is: P001
<img width="1910" height="1005" alt="Screenshot 2026-12-04 203537" src="https://github.com/user-attachments/assets/2dc5c708-e7a3-413d-bdce-047f0aa9e838" />

2. Doctor Registration

* First Name: Diana
* Last Name: Spencer
* Specialty: Cardiology

Expected Output: 
Doctor Registered successfully 
Your CareBridge ID is D001
<img width="1917" height="1011" alt="Screenshot 2026-12-04 203755" src="https://github.com/user-attachments/assets/1dd35863-703f-4697-a339-f5665273a89c" />

3. Invalid Patient Info

* First Name: Bob
* Last Name: Manly
* CareBridge ID: P001

Expected Output: User not found. Please check your details
<img width="1917" height="1020" alt="Screenshot 2026-12-04 203955" src="https://github.com/user-attachments/assets/e08a84c8-0479-4ae9-8190-c7ca1d268d7e" />

4. Vital Sign Alert
   Enter the patient's vital sign readings

* Temperature: 38
* Heart Rate: 65
* Systolic Blood Pressure: 119
* Diastolic Blood Pressure: 70
* Respiratory Rate: 40

Reading saved for this session

Expected Output: Vital Sign Alert: 

Respiratory rate is outside the vital limit
The reading require appropriate human review
<img width="1917" height="1020" alt="Screenshot 2026-12-04 204320" src="https://github.com/user-attachments/assets/b968ceae-d686-4b05-b35d-1236e26e963f" />


## Manual Testing and Validation

Test Case            | Input |          Expected Output        |        Actual Output           | Results|

Invalid Patient Menu Choice  |   6   | Enter a number between 1 and 5  | Enter a number between 1 and 5  | Pass   |

Invalid numeric reading  |   2   | Enter a temperature between 25 and 45  | Enter a temperature between 25 and 45  | Pass   |

Invalid age |   -2   | Please enter a number between 0 and 120  |Please enter a number between 0 and 120 | Pass   |

Invalid Patient ID (from doctor) |   P009   | Patient not found  | Patient not found  | Pass   |

Invalid Doctor Menu Choice  |   0   | Enter a number between 1 and 6  |Enter a number between 1 and 6  | Pass   |

<img width="1917" height="1015" alt="Screenshot 2026-12-04 211239" src="https://github.com/user-attachments/assets/56849cf4-d42e-4d04-9db3-6b7554185950" />

<img width="1915" height="1017" alt="Screenshot 2026-12-04 211909" src="https://github.com/user-attachments/assets/b246038c-b06d-4c9e-a2d1-8d313e6677ed" />

<img width="1917" height="1015" alt="Screenshot 2026-12-04 212033" src="https://github.com/user-attachments/assets/7e2cf673-33d8-4430-8cf2-772d573bb51c" />

<img width="1917" height="1017" alt="Screenshot 2026-12-04 212245" src="https://github.com/user-attachments/assets/db3f9022-5d7c-4f52-a7e1-1c9ef96c63b0" />


## AI Assistance Disclosure

Name and Version of the AI tool : ChatGPT

How did you use this tool? It was used for brainstorming, structuring (Setting up the layout or editing headings for professional scanability.) and Reviewing (Checking grammar, tone, or evaluating my indicators against SMART criteria. )

Provide a Sample Prompt: I prompted the chat to create a section of the code I did not have but thought I needed at the time, so I could know if it would be a lengthy thing to add to what we had already have given me and my group mate was rushing to complete this as we did procrastinate quite a lot leading up the the project making us exclude important thing like a file to save the information even when the program is closed and a better alarming system. "Could you please generate what else is needed based on what I asked (or what you think makes sense to add given the time and requirement)". Truthfully, that is what was asked.

Student Confirmation Statement: I confirm that while AI was used for automated document analysis, rapid early draft compilation, or editing, I have personally verified all facts, critically audited the output, and ensured the final text accurately reflects my own understanding and organizational context. 

## Declaration of Authorship
<img width="897" height="787" alt="image" src="https://github.com/user-attachments/assets/d924ed31-7de5-44fb-8ac7-3578daaf5367" />

<img width="1012" height="827" alt="image" src="https://github.com/user-attachments/assets/1b701671-6d80-41a3-8c7e-bd5364e57de4" />


## Member Contribution Report

Group Member     |        Contribution

Raeann Reynolds  |   Wrote parts of the code, implemented the registration and login features, implemented the input validations                      and Wrote the ReadMe and Project Proposal

Leighton Laidlaw |   Wrote Parts of the Code, developed the patient and doctor menus, created the vital-sign monitoring and                           alert functions


### References

Caroline Crider. June 24, 2026. Access To Quality Health Care In Jamaica. The Borgen Project
https://borgenproject.org/quality-health-care-in-jamaica/


Embassy of Jamaica. October 3, 2025. Minister Tufton Sounds Alarm on Caribbean Healthcare Crisis: Region Faces Critical Shortage of 600,000 Health Professionals by 2030. Jamaica Information Service
https://jis.gov.jm/minister-tufton-sounds-alarm-on-caribbean-healthcare-crisis-region-faces-critical-shortage-of-600000-health-professionals-by-2030/


Kaiser Family Foundation (KKF). October 23, 2026. Americans’ Challenges with Health Care Costs. Kaiser Family Foundation
https://www.kff.org/health-costs/americans-challenges-with-health-care-costs/


Katarzyna Lewandowska, Magdalena Mikłas, Magdalena Wujtewicz,
Wioletta A. Mȩdrzycka-Dąbrowska. April 2026. Improving alarm management to reduce alarm fatigue in critical care: a mixed-methods study. Intensive and Critical Care Nursing (Science Direct)
https://www.sciencedirect.com/science/article/pii/S0964339725003167



