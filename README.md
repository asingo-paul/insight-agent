# Insight-Agent — AWS Deployment

##  Project Overview

**Insight-Agent** is a Python AI microservice that accepts JSON text input and returns key statistics such as word count and character count.
It’s containerized, stored in **Amazon ECR**, and deployed to **AWS App Runner** with **Terraform** for Infrastructure-as-Code.
GitHub Actions handles CI/CD for automated deployments.

---

**Design Decisions**

I used AWS App Runner because it makes deploying and scaling container apps super easy without managing servers.

For security, I rely on AWS IAM roles and keep secrets out of the code by using environment variables and AWS’s secret management tools. All data goes through secure HTTPS.

The CI/CD pipeline runs on GitHub Actions — it builds the Docker image, pushes it to AWS ECR, and updates the App Runner service automatically whenever I push new code.

**Setup & Deployment**

1. Set up an AWS account and create an IAM user with permissions for ECR and App Runner.

2. Clone the repo locally.

3. Configure your AWS credentials and any app environment variables (keep secrets out of the repo).

4. Run Terraform to create all necessary AWS resources.

5. Either build and push the Docker image yourself or let GitHub Actions handle it.

6. Once deployed, use the API endpoint from App Runner to interact with the service.

7. There is an instruction below on how to check and test the API
## Features

* Accepts JSON payload:

  ```json
  {"text": "I love cloud engineering!"}
  ```
* Returns:

  ```json
  {
    "original_text": "I love cloud engineering!",
    "word_count": 4,
    "character_count": 27
  }
  ```
* Runs in a **lightweight Python 3.12 debian-based Docker container**.
* Fully automated provisioning with **Terraform**.
* Deployed serverlessly via **AWS App Runner**.
* Private ECR repository with authentication handled by AWS IAM roles.

---

##  Tech Stack

| Component          | Technology     |
| ------------------ | -------------- |
| Language           | Python 3.12    |
| Framework          | Flask          |
| Containerization   | Docker         |
| Deployment         | AWS App Runner |
| Container Registry | Amazon ECR     |
| IaC                | Terraform      |
| CI/CD              | GitHub Actions |

---
## Test application

<img width="1898" height="992" alt="Screenshot from 2025-08-09 11-26-39" src="https://github.com/user-attachments/assets/c6e36f0b-240d-4916-8823-5016f86fcbf4" />


##  Deployment Workflow

### 1️ **Build & Tag Docker Image**

```bash
docker build --no-cache -t insight-agent:v1.0 .
docker tag insight-agent:v1.0 867251709990.dkr.ecr.us-east-1.amazonaws.com/insight-agent:v1.0
```
<img width="1894" height="893" alt="Screenshot from 2025-08-09 10-09-32" src="https://github.com/user-attachments/assets/a1595426-63c6-43d3-9f1d-375f031f94fd" />

---

### 2 **Push to Amazon ECR**

```bash
aws ecr get-login-password --region us-east-1 \
  | docker login --username AWS --password-stdin 867251709990.dkr.ecr.us-east-1.amazonaws.com
docker push 867251709990.dkr.ecr.us-east-1.amazonaws.com/insight-agent:v1.0
```
<img width="1870" height="971" alt="Screenshot from 2025-08-08 17-42-28" src="https://github.com/user-attachments/assets/e4998050-3112-4dc5-81b7-b7af21df1375" />

---
### 3️ **Provision AWS Infrastructure (Terraform)**

```bash
terraform init
terraform apply -auto-approve
```

Terraform provisions:

* Amazon ECR repository 
* AWS App Runner service
* IAM roles & permissions

---

*Terraform apply*

<img width="1920" height="1080" alt="Screenshot from 2025-08-09 13-08-32" src="https://github.com/user-attachments/assets/85d30873-815f-4b22-9e3d-693b302e7df2" />

---

*creating policies*

<img width="1920" height="1080" alt="Screenshot from 2025-08-09 11-53-13" src="https://github.com/user-attachments/assets/ca1e2197-bd87-4ce4-84c5-b54d369cc926" />

---

*attach policy*

<img width="1920" height="1080" alt="Screenshot from 2025-08-09 11-53-30" src="https://github.com/user-attachments/assets/65d25f37-27e4-4acb-a341-0d8f2ee5c6db" />

---
### 4️ **Deploy to App Runner**

Terraform automatically links ECR to App Runner and starts deployment.
Once deployed, retrieve your service URL from the AWS console:

```
https://ir2m2ei8vk.us-east-1.awsapprunner.com/analyze
```
![WhatsApp Image 2025-08-09 at 15 50 20](https://github.com/user-attachments/assets/55c9dbea-7559-499a-a1a6-ff44174b3b93)


---

### 5 **Test the API**

```bash
curl -X POST "https://ir2m2ei8vk.us-east-1.awsapprunner.com/analyze" \
  -H "Content-Type: application/json" \
  -d '{"text": "I love cloud engineering!"}'
```



**Response:**

```json
{
  "original_text": "I love cloud engineering!",
  "word_count": 4,
  "character_count": 27
}
```


 **terminal output screenshot** here:


<img width="1920" height="1080" alt="Screenshot from 2025-08-09 13-19-05" src="https://github.com/user-attachments/assets/7d01d613-b8ff-4076-a001-430f4848331c" />

---

## CI/CD with GitHub Actions

Every push to `main` triggers:

1. Docker image build
2. Push to ECR
3. App Runner deployment update via Terraform

**GitHub Actions workflow run screenshot**:


<img width="1869" height="1007" alt="Screenshot from 2025-08-09 15-07-08" src="https://github.com/user-attachments/assets/581d0f63-c079-433e-8a05-ffacf538d664" />

---

## Achievements

*  Fully containerized Python app using minimal **Python 3.12 Alpine** image.
*  Automated provisioning with **Terraform** (repeatable deployments).
*  Private **ECR** repo for secure container storage.
*  **Serverless deployment** with AWS App Runner.
*  Terminal-based API testing via `curl`.
*  CI/CD automation with **GitHub Actions**.
