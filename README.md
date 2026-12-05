ClaimVision AI
---------------
See Damage. Estimate Cost. Detect Fraud.

Python
FastAPI
React
License MIT
Track
|ClaimVision AI is an AI-powered visual intelligenceplatform for automated vehicle insurance claims |assessment.
ClaimVision AI analyzes accident images to detect damaged components, classify damage severity, estimate repair costs, and identify potentially fraudulent claims — in seconds, not days

--------------------------------------------------------------------------------------------------
Executive Summary
------------------
Manual vehicle claim assessment is slow, inconsistent, and vulnerable to fraud.
Surveyors take 3-7 days, estimates vary across regions, and approximately 10% of
claims involve manipulation or duplication.
ClaimVision AI solves this by turning a single accident photo into a complete,
auditable claim report using multimodal vision AI.
Our Mission: Reduce claim processing time by 80%, improve assessment
consistency, and minimize fraud exposure across the global motor insurance
market.

---------------------------------------------------------------------------------------------------
Problem Statement
------------------
Insurance companies spend significant time and resources manually assessing
vehicle damage after accidents
Slow: Manual inspection cycles delay settlement and frustrate customers
Inconsistent: Human judgment varies across surveyors and regions
Vulnerable: Existing process is exposed to duplicate submissions, edited
images, and inflated claims

---------------------------------------------------------------------------------------------------
Solution Overview
------------------
One photo becomes a complete claim assessment
______________________________________
Use Uploads Vehicle Image             

↓                                     

Image Processing (OpenCV+YOLOv8)

↓

Damage Detection Module

↓

Severity Classification

↓

Cost Estimation Engine

↓

Fraud Detection Module

↓

Final Claim Report
________________________________________
---------------------------------------------------------------------------------------------------
Core Capabilities
------------------
1. Damage Detection
Identifies damaged vehicle components: Bumper, Door, Headlight, Windshield,
Fender, Hood.

2. Severity Classification
Minor — Surface damage
Moderate — Dents and partial damage
Severe — Major structural damage
Total Loss — Beyond economical repair

3. Repair Cost Prediction
Provides an approximate repair cost range based on damage type, severity, and
part.
Example:
Front Bumper Damage | Severity: Moderate | Estimated Cost: ₹15,000 - ₹25,000

4. Fraud Detection
Duplicate image submissions
Edited / manipulated images
Multiple claims from the same vehicle
Fraud Detection Methodology: Perceptual Hashing (pHash) to detect duplicate and
manipulated images, with SHA-256 for secure claim verification and audit trail.
---------------------------------------------------------------------------------------------------
AI Models Evaluated — Track 2: Visual Problem & Model Evaluation
-----------------------------------------------------------------
This project evaluates multiple vision models on the same image family — vehicle
accident and damage images — to benchmark performance on real-world
insurance tasks

<img width="721" height="287" alt="image" src="https://github.com/user-attachments/assets/8f5521e7-c595-4fd7-a5ab-065d1cca4cbc" />

---------------------------------------------------------------------------------------------------
Evaluation Metrics
------------------
<img width="741" height="397" alt="image" src="https://github.com/user-attachments/assets/3cdcb78b-cf97-4d9d-b13f-a7a7448dd510" />

---------------------------------------------------------------------------------------------------
Target User
------------
Insurance Companies — Automate first-level assessment at scale
Surveyors — Faster, evidence-backed field verification
Vehicle Owners — Transparent, instant claim status
Automobile Service Centers — Accurate repair estimates

---------------------------------------------------------------------------------------------------
Dataset
--------
Image Family: Vehicle accident and damage images
Categories: Front Bumper Damage, Rear Damage, Side Collision, Windshield
Damage, Total Loss Vehicles
Potential Sources: Car Damage Dataset (Kaggle), Stanford Cars, Vehicle Damage
Detection datasets

---------------------------------------------------------------------------------------------------
Sample Output:
--------------
<img width="726" height="297" alt="image" src="https://github.com/user-attachments/assets/f8e7364b-bd1e-491e-8d84-cc4368c78d79" />

---------------------------------------------------------------------------------------------------
Tech Stack
-----------
Frontend: React, Tailwind CSS
Backend: Python, FastAPI
AI/ML: OpenCV, YOLOv8, GPT-4 Vision, Gemini Vision
Database: MongoDB
Deployment: Docker

---------------------------------------------------------------------------------------------------
Innovation
-----------
Most existing solutions only detect damage.
ClaimVision AI combines:
Damage Assessment + Cost Prediction + Fraud Detection + Multi-Model Benchmarking

This delivers a decision-ready, evaluatable claim system — not just a detection
demo — directly supporting insurance claim automation.

---------------------------------------------------------------------------------------------------

Project Structure
------------------

<img width="732" height="167" alt="image" src="https://github.com/user-attachments/assets/092c82ac-178c-4bfa-93dd-0161427f7e7f" />
<img width="736" height="293" alt="image" src="https://github.com/user-attachments/assets/56d94a20-d855-423b-9bb5-6103ada5a9cd" />

---------------------------------------------------------------------------------------------------
Quick Start
------------
git clone https://github.com?Varshini1412-ai/ClaimVision-AI.git
cd ClaimVision-AI
pip install -r requirements.txt
uvicorn backend.main:app --reload

---------------------------------------------------------------------------------------------------
Team
-----
Amperayani Venkata Sai Deva Varshini- Founder & Product Lead
Singampalli Sri Harini- AI/ML & Engineering Lead

---------------------------------------------------------------------------------------------------
License
--------
This project is under the MIT License. See LICENSE for details.

---------------------------------------------------------------------------------------------------

