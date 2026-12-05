"""Curated syllabus enhancements, groupings, and 7-mark exam-ready solutions for DevOps Engineering (MC03094111)."""

SUBJECT_META = {
    "slug": "devops",
    "shortName": "DevOps",
    "accentColor": "#7c3aed",
    "unitOverrides": {
        1: {"title": "Introduction to DevOps, Agile vs DevOps & Lifecycle", "topics": ["DevOps Objectives", "Benefits & Challenges", "Agile vs DevOps", "DevOps Lifecycle"]},
        2: {"title": "Source Code Management (Git & GitHub)", "topics": ["SCM Importance", "Git vs GitHub", "Branching, Merging & Conflict Resolution"]},
        3: {"title": "GitHub Actions & Collaboration Workflows", "topics": ["GitHub Actions Workflows", "Triggers, Jobs & Steps"]},
        4: {"title": "Introduction to Continuous Integration (CI)", "topics": ["CI Concepts & Importance", "CI/CD Pipeline Efficiency"]},
        5: {"title": "Jenkins: Installation, Configuration & Plugins", "topics": ["Jenkins Setup", "Jenkins Plugins Ecosystem"]},
        6: {"title": "Automating Builds & Tests with Jenkins", "topics": ["Automated Testing Jobs", "Jenkins Pipeline Triggers"]},
        7: {"title": "Continuous Delivery & Continuous Deployment", "topics": ["Continuous Delivery vs Continuous Deployment"]},
        8: {"title": "Configuration Management: Ansible Basics", "topics": ["Configuration Management", "Ansible Architecture & Playbooks"]},
        9: {"title": "Containerization: Docker Fundamentals", "topics": ["Containers vs Virtual Machines", "Docker Architecture", "Images, Containers & Registries"]},
        10: {"title": "Docker Compose, DockerHub & Dockerfile", "topics": ["Dockerfile Purpose & Instructions", "Docker Compose Multi-Container Apps"]},
        11: {"title": "Kubernetes Basics: Pods, Services & ReplicaSets", "topics": ["Kubernetes Architecture & Control Plane", "Orchestration Advantages"]},
        12: {"title": "Kubernetes Deployment & Orchestration", "topics": ["Deployment Manifests", "Scaling & Self-Healing"]},
        13: {"title": "Monitoring & Logging (ELK, Prometheus, Grafana)", "topics": ["Monitoring & Feedback Importance", "ELK Stack Architecture"]},
        14: {"title": "DevOps Security & Best Practices", "topics": ["DevSecOps Security Best Practices", "Compliance & Audit Automation"]},
        15: {"title": "DevOps Capstone Discussion & Project Integration", "topics": ["Capstone Pipeline Security Plan", "End-to-End Integration"]},
    },
}

QUESTIONS = [
    {
        "id": "devops-01",
        "unitNumber": 9,
        "topics": ["Containers vs Virtual Machines"],
        "coreRelevance": 13,
        "primaryQuestion": "Define containerization. Compare Docker containers with traditional Virtual Machines (VMs) in terms of architecture, performance, and resource utilization.",
        "sources": [("Winter 2025", "Q.4 OR (a)"), ("Summer 2026", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Containerization** is a fast, lightweight way to pack an application together with all its needed tools (code, libraries, runtime, and settings) into one small, separate box called a **container**. Unlike traditional **Virtual Machines (VMs)**, containers do **not** install a whole second Operating System—they share the host computer's main OS kernel, making them tiny, super fast to boot, and easy to pack onto servers.

---

### 2. Detailed Explanation
Understanding how Docker containers beat heavy Virtual Machines in speed and RAM comes down to how they use the Operating System:

1. **Virtual Machines Copy Whole Computers (Hypervisor + Guest OS):**
   - VMs use software called a **Hypervisor** (like VMware, Hyper-V, VirtualBox, or KVM) to create fake virtual hardware (fake CPU, RAM, disk).
   - Every single VM must install and boot its own full **Guest OS** (a full Windows or Linux copy), eating gigabytes of disk and RAM before your app even opens!
2. **Docker Containers Share the Host OS Kernel:**
   - Containers skip the Guest OS completely. Docker runs containers directly on the **Host OS Kernel**, using Linux **namespaces** (private rooms for files/network) and **cgroups** (limits on how much CPU/RAM each app gets).
3. **Startup Speed (Seconds vs. Minutes):**
   - VMs go through full BIOS and OS startup, taking **minutes**; containers just launch an isolated program process and boot in **1–2 seconds**.
4. **Memory & CPU Savings:**
   - VMs lock up large fixed RAM blocks for each separate OS. Containers only use the RAM their app actually needs and share read-only image layers—cutting wasted memory by 70–90%!
5. **Disk Size & Server Capacity:**
   - A VM image takes **5–30 GB**; a container image takes only **15–200 MB**. That means one server that fits 10 VMs can easily run **100+ containers**.
6. **Same Behavior Everywhere:**
   - A Docker image works the exact same way on your laptop, in CI testing, and on live cloud servers.

---

### 3. Visual Architecture & Comparison Table

```text
   VIRTUAL MACHINES (Hypervisor)             DOCKER CONTAINERS (Container Engine)
+------------------------------------+     +------------------------------------+
|   App A    |   App B    |   App C  |     |   App A    |   App B    |   App C  |
|  Libs/Code |  Libs/Code | Libs/Code|     |  Libs/Code |  Libs/Code | Libs/Code|
|  Guest OS  |  Guest OS  | Guest OS |     +------------------------------------+
+------------------------------------+     |   Docker Engine / containerd       |
|   Hypervisor (VMware / KVM / HV)   |     +------------------------------------+
+------------------------------------+     |           Host OS Kernel           |
|         Host OS / Hardware         |     +------------------------------------+
+------------------------------------+     |              Hardware              |
```

| Point of Comparison | Docker Containers | Traditional Virtual Machines (VMs) |
|---|---|---|
| **How It Works** | Shares **Host OS Kernel** | Emulates hardware via **Hypervisor** |
| **Operating System** | **No extra Guest OS** | Full separate **Guest OS** inside every VM |
| **Start Speed** | Very fast (**1–2 seconds**) | Slow (**1–5 minutes**) |
| **Disk & Image Size** | Tiny (**15 MB – 200 MB**) | Huge (**several GBs** per VM) |
| **RAM / CPU Used** | Very low; shared dynamically | High; fixed RAM locked per VM |
| **App Speed** | Near full native speed | Slightly slower due to Hypervisor layer |
| **How Many Fit on 1 Server** | Many (**50–100+ containers**) | Few (**5–15 VMs**) |
| **Isolation / Walls** | Process-level (`namespaces` + `cgroups`) | Strong hardware-level isolation |
| **Real Tools** | Docker, Podman, containerd | VMware ESXi, VirtualBox, Hyper-V, KVM |

---

### 4. Practical Working Scenario
Suppose a shopping site needs **6 services** (Login API, Orders API, Payment API, UI, Redis, PostgreSQL):
- **Using VMs:** Starting 6 separate Linux VMs (2 GB RAM each = 12 GB just for idle OS copies!) takes minutes on a laptop and slows down testing.
- **Using Docker Containers:** All 6 services start in **under 3 seconds** using less than **1.5 GB RAM** total, sharing one kernel cleanly.

---

### 5. Advantages & When VMs Still Win
- **Container Wins:** Super fast CI/CD builds, instant scaling, low cloud server bills, and identical laptop-to-cloud runs.
- **When VMs Win:** VMs offer stronger kernel-level walls for strict security, or when running Windows and Linux side-by-side on one physical box. (Often cloud companies run Docker containers *inside* cloud VMs!)

---

### 6. Exam Memory Hook
- **VM = Hardware copy + Guest OS (Minutes, GBs)**; **Container = Shared Kernel (Seconds, MBs)**.
- **3 Big Container Wins:** *Fast 2-second boot, Tiny MB size, High server density*.
- Remember Linux helpers: **Namespaces** (private space) + **cgroups** (CPU/RAM caps).""",
        "examTip": "Draw the side-by-side layer diagram and compare **Shared Kernel, Boot Time, Image Size, RAM Usage, Density, and Isolation** cleanly in a table.",
    },
    {
        "id": "devops-02",
        "unitNumber": 3,
        "topics": ["GitHub Actions Workflows", "Triggers, Jobs & Steps"],
        "coreRelevance": 12,
        "primaryQuestion": "Explain GitHub Actions, its workflow stages, triggers, and how it facilitates automation in software development.",
        "sources": [("Winter 2025", "Q.2 (b)"), ("Summer 2026", "Q.2 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**GitHub Actions** is a built-in automation and CI/CD tool inside GitHub. By saving simple YAML instruction files inside `.github/workflows/`, your repository can automatically build, test, check security, build Docker images, and deploy your app whenever an event happens (like pushing code or opening a Pull Request)—without setting up a separate Jenkins server.

---

### 2. Detailed Explanation

#### A. Main Parts of a GitHub Actions Workflow
1. **Events / Triggers (`on:`):** Rules that wake up the pipeline automatically—such as `push` (new commit), `pull_request` (code review opened), `schedule` (timed cron job), or `workflow_dispatch` (manual Run button).
2. **Workflows (`.github/workflows/*.yml`):** The main YAML automation files stored right in your repository.
3. **Jobs (`jobs:`):** Big named stages (like `test` or `build-and-deploy`) running on clean cloud machines (`runs-on: ubuntu-latest`). Jobs run **at the same time (parallel)** unless you chain them in order using `needs:`.
4. **Steps & Actions (`steps:`):** Line-by-line tasks inside a job. A step either reuses a ready-made Marketplace Action (`uses: actions/checkout@v4`) or runs a normal terminal command (`run: npm test`).
5. **Runners:** Fresh temporary cloud virtual machines (Ubuntu Linux, Windows, or macOS) that boot cleanly for each job and disappear afterward.
6. **Secrets & Artifacts:** Password vault (`${{ secrets.DOCKER_TOKEN }}`) hides login keys safely, while artifacts pass built files from one job to the next.

#### B. How GitHub Actions Automates Software Work
7. **Automatic Pull Request Checks:** Runs tests and style checkers on every Pull Request before teammates merge code.
8. **Multi-OS / Multi-Version Testing (`matrix`):** Automatically tests your app across Windows, Linux, Node 18, and Node 20 in one shot.
9. **Auto-Packaging & Deploying:** Automatically builds Docker images, pushes them to Docker Hub, and updates live servers (or GitHub Pages) whenever code lands on `main`.

---

### 3. Visual Flow & Triggers Table

```text
[GitHub Event: push / pull_request / schedule]
                |
                v
+-------------------------------------------------------------------+
|               Workflow (.github/workflows/ci-cd.yml)              |
|  +-------------------------+       +---------------------------+  |
|  | Job 1: build-and-test   |       | Job 2: docker-release     |  |
|  | (ubuntu-latest runner)  | ----> | (needs: build-and-test)   |  |
|  | 1. Checkout code        |       | 1. Build Docker Image     |  |
|  | 2. Setup Node.js        |       | 2. Login with Secrets     |  |
|  | 3. Run npm test         |       | 3. Push Image to Hub      |  |
|  +-------------------------+       +---------------------------+  |
+-------------------------------------------------------------------+
```

| Trigger (`on:`) | When It Starts | Everyday Automation Use |
|---|---|---|
| **`push`** | Code pushed to a branch (`main`) | Run tests & deploy updates |
| **`pull_request`** | PR opened or updated | Check tests & lint before merge |
| **`schedule`** | Fixed cron clock (`0 2 * * *`) | Nightly security & backup jobs |
| **`workflow_dispatch`** | Click button in GitHub UI | Manual production deploy / hotfix |

---

### 4. Practical YAML Workflow Example (`.github/workflows/ci-cd.yml`)
```yaml
name: DevOps CI-CD Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Source Code
        uses: actions/checkout@v4

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: "20"

      - name: Install & Run Tests
        run: |
          npm ci
          npm test

  docker-release:
    needs: build-and-test
    if: github.ref == 'refs/heads/main' && github.event_name == 'push'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Log in to Docker Hub
        uses: docker/login-action@v3
        with:
          username: ${{ secrets.DOCKER_USER }}
          password: ${{ secrets.DOCKER_PASS }}
      - name: Build and Push Image
        run: |
          docker build -t myorg/webapp:${{ github.sha }} .
          docker push myorg/webapp:${{ github.sha }}
```

---

### 5. Advantages & Limitations
- **Advantages:** Zero CI server setup needed, connects straight to GitHub PRs and Secrets, thousands of free ready-made Actions, and easy YAML syntax.
- **Limitations:** Works only inside GitHub; private repos have monthly free minute caps.

---

### 6. Exam Memory Hook
- **5-Step Order:** **Event (`on:`) -> Workflow (`.github/workflows/*.yml`) -> Jobs (`runs-on`, `needs:`) -> Steps (`uses:` / `run:`)**.
- **4 Triggers:** `push`, `pull_request`, `schedule`, `workflow_dispatch`.
- **Job Rule:** Jobs run **in parallel** unless ordered with **`needs:`**.""",
        "examTip": "Show the **Event -> Workflow -> Jobs (`needs:`) -> Steps (`uses`/`run`)** structure and write a clean `.github/workflows/ci-cd.yml` snippet using `secrets`.",
    },
    {
        "id": "devops-03",
        "unitNumber": 7,
        "topics": ["Continuous Delivery vs Continuous Deployment"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain and differentiate between Continuous Delivery and Continuous Deployment in DevOps.",
        "sources": [("Winter 2025", "Q.3 OR (b)"), ("Summer 2026", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
Both **Continuous Delivery** and **Continuous Deployment** are final stages of a DevOps pipeline after Continuous Integration (CI). In **Continuous Delivery**, code is tested automatically and placed ready to launch, **but a human must click "Approve"** before going live to real users. In **Continuous Deployment**, there is **no human button**—every change that passes all automated tests goes straight to live users automatically!

---

### 2. Detailed Explanation
1. **Same Beginning (CI + Packaging):**
   - Both start the exact same way: developer pushes code -> server builds it -> runs unit tests -> builds a ready package or Docker image.
2. **How Continuous Delivery Works:**
   - The pipeline puts the app on a **Staging / Testing server** and runs automated API and load tests.
   - Then it **stops and waits** for a Manager, QA Lead, or Client to review business timing and manually hit **Deploy to Production**.
3. **How Continuous Deployment Works:**
   - Skips the final human approval pause completely. As soon as every automated test and security check turns green, the new code rolls out straight to live customers—often many times every single day!
4. **What Continuous Deployment Needs to Be Safe:**
   - Because no human double-checks the push, teams need **rock-solid automated tests**, gradual rollouts (**Canary / Blue-Green releases**), and **auto-monitoring** that instantly undoes the release if errors spike.
5. **Which One Companies Pick:**
   - Banks, hospitals, and regulated businesses pick **Continuous Delivery** (for human sign-off); fast web/app teams (Netflix, Amazon) love **Continuous Deployment**.

---

### 3. Visual Pipeline Comparison & Difference Table

```text
Continuous Integration:  [Code] -> [Build] -> [Unit Tests]
                                                   |
Continuous Delivery:     [Code] -> [Build] -> [Tests] -> [Staging] --(HUMAN APPROVES)--> [Production]
                                                                            ^
Continuous Deployment:   [Code] -> [Build] -> [Tests] -> [Staging] ---(AUTO PUSH)------> [Production]
```

| Difference Point | Continuous Delivery | Continuous Deployment |
|---|---|---|
| **Final Push to Live Users** | Needs **manual human approval** | **100% automatic** (zero human click) |
| **Pause Before Go-Live?** | Yes (waits at release gate) | **No pause** after tests pass |
| **How Often Released** | Daily, weekly, or planned dates | Continuous (multiple times a day) |
| **Testing Needed** | Strong automated unit & API tests | **Very strong** E2E + Canary auto-checks |
| **Handling Failures** | Scheduled checks / manual undo | **Auto-rollback** triggered by alerts |
| **Best Fit For** | Banking, Healthcare, Enterprise software | SaaS websites, E-commerce, Cloud APIs |

---

### 4. Practical Walkthrough Example (Online Checkout App)
1. **Continuous Delivery Example:** A developer fixes a GST tax bug and merges to `main`. Jenkins builds `checkout:v2.1`, deploys to Staging, passes all tests, and messages Slack: *"v2.1 ready—Approve Production?"* The manager waits until midnight after peak shopping hours and clicks **Approve**.
2. **Continuous Deployment Example:** The exact same merge passes all tests and automatically sends **5% of live traffic** to `checkout:v2.1`. When Prometheus sees zero crashes for 5 minutes, Kubernetes promotes it to **100% live users** automatically!

---

### 5. Advantages & Challenges
- **Advantages:** Stops scary "release weekend" bugs, saves manual work, and keeps code always shippable.
- **Challenges:** Slow or buggy test suites break Continuous Deployment; teams must trust monitoring and feature flags before removing manual sign-off.

---

### 6. Exam Memory Hook
- **Continuous Delivery = Auto up to Staging + Human Click to Production** (*"Always ready to ship"*).
- **Continuous Deployment = Auto ALL the way to Production** (*"Zero human click"*).
- Draw the two-line arrow diagram showing **Human Approval vs Auto** between Staging and Production!""",
        "examTip": "Draw the stacked diagram showing **Human Approval vs Automatic** between Staging and Production, plus a clear 6-row comparison table.",
    },
    {
        "id": "devops-04",
        "unitNumber": 8,
        "topics": ["Configuration Management", "Ansible Architecture & Playbooks"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Configuration Management? Explain Ansible architecture, its working, and its role in DevOps.",
        "sources": [("Winter 2025", "Q.3 OR (a)"), ("Summer 2026", "Q.3 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Configuration Management (CM)** means automatically keeping all servers, installed packages, OS settings, and app files **matched, clean, and tracked** across dev, test, and production machines. **Ansible** is a simple, free, **agentless** automation tool that uses easy-to-read YAML files called **Playbooks** to set up and manage many servers at once over normal **SSH**.

---

### 2. Detailed Explanation

#### A. Why Configuration Management Matters
1. **Stops Messy Manual Server Differences ("No Drift"):** When admins log into servers by hand and tweak settings, test and live servers stop matching. CM guarantees 1 server or 1,000 servers stay 100% identical using code saved in Git.
2. **Safe to Re-Run ("Idempotency"):** If a package is already installed, running an Ansible Playbook a second or fifth time does nothing harmful—it only fixes things that are missing or changed.

#### B. Main Parts of Ansible Architecture
3. **Control Node (Boss PC):** Your laptop or CI server with Python and Ansible installed where you run `ansible-playbook` commands.
4. **Managed Nodes (Target Servers):** The remote Linux/Windows servers Ansible configures. Because Ansible is **agentless**, you do **NOT** have to install any special Ansible agent program on those servers—normal **SSH + Python** is enough!
5. **Inventory (`hosts.ini`):** A plain list of server IP addresses grouped nicely (`[webservers]`, `[dbservers]`).
6. **Playbooks (`*.yml`):** Easy YAML recipe files telling Ansible *what* should be on each server group (ordered **Tasks**, plus **Handlers** that restart services only if a config file changed).
7. **Modules (`apt`, `copy`, `service`, `user`):** Tiny built-in Python helper scripts that Ansible pushes temporarily over SSH to do tasks, then deletes cleanly when finished.

---

### 3. Visual Architecture & Comparison Table

```text
+-------------------------------------------------------+
|                ANSIBLE CONTROL NODE                   |
|  +---------------+  +------------+  +--------------+  |
|  | Playbooks.yml |  | Inventory  |  |   Modules    |  |
|  | (YAML Recipe) |  | (hosts.ini)|  | (apt/service)|  |
|  +-------+-------+  +-----+------+  +------+-------+  |
+----------|----------------|----------------|----------+
           |     Push Tasks over SSH / WinRM (No Agent Needed!)
     +-----+----------------+----------------+
     v                                       v
+-----------------------+       +-----------------------+
|   Managed Node 1      |       |   Managed Node 2      |
|   (web1.example.com)  |       |   (db1.example.com)   |
|   Just SSH + Python   |       |   Just SSH + Python   |
+-----------------------+       +-----------------------+
```

| Point | Older Tools (Chef / Puppet) | Ansible (Modern Choice) |
|---|---|---|
| **Needs Agent Installed?** | Yes (extra software on every server) | **No — Agentless** (just SSH / WinRM) |
| **Direction** | Pull (servers ask boss periodically) | **Push** (Control Node pushes right away) |
| **Language** | Custom Ruby code | Simple human-readable **YAML** |
| **Setup Speed** | Complex keys & setup | Works out of the box immediately |

---

### 4. Practical Working Example (`hosts.ini` + `deploy_nginx.yml`)
1. **List Server IPs (`hosts.ini`):**
   ```ini
   [webservers]
   192.168.1.10 ansible_user=ubuntu
   192.168.1.11 ansible_user=ubuntu
   ```
2. **Write YAML Playbook (`deploy_nginx.yml`):**
   ```yaml
   - name: Install and Start NGINX on Web Servers
     hosts: webservers
     become: true
     tasks:
       - name: Install nginx package
         ansible.builtin.apt:
           name: nginx
           state: present
           update_cache: true

       - name: Copy website index.html
         ansible.builtin.copy:
           src: ./index.html
           dest: /var/www/html/index.html
         notify: Restart nginx

     handlers:
       - name: Restart nginx
         ansible.builtin.service:
           name: nginx
           state: restarted
   ```
3. **Run One Command:** `ansible-playbook -i hosts.ini deploy_nginx.yml`. Ansible connects over SSH to both servers, installs `nginx`, copies `index.html`, and restarts `nginx` cleanly!

---

### 5. Advantages, Disadvantages & DevOps Role
- **Advantages:** No agent installation hassle, easy YAML syntax, safe re-running (**idempotent**), and connects cleanly to Jenkins / GitHub Actions.
- **Disadvantages:** Pushing to 10,000+ servers at once over SSH can run slower than agent-based tools.
- **Role in DevOps:** Automates server setup, security updates, database installs, and app deployments without human typing errors.

---

### 6. Exam Memory Hook
- **Configuration Management** keeps servers identical and stops manual errors.
- **3 Golden Ansible Words:** **Agentless (SSH)**, **Push-based**, **Idempotent YAML Playbooks**.
- **5 Architecture Pieces:** *Control Node, Managed Nodes, Inventory, Playbooks, Modules (+ Handlers)*.""",
        "examTip": "Draw **Control Node (Playbook + Inventory + Modules) --[SSH]--> Managed Nodes**, highlight **Agentless & Idempotent**, and include a brief YAML Playbook.",
    },
    {
        "id": "devops-05",
        "unitNumber": 9,
        "topics": ["Images, Containers & Registries"],
        "coreRelevance": 12,
        "primaryQuestion": "Explain Docker images, containers, and registries. Show how to create and run a Docker container from a pre-built image with commands.",
        "sources": [("Winter 2025", "Q.2 OR (b)"), ("Summer 2026", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker** uses three simple building blocks to package and run apps cleanly anywhere: a **Docker Image** (a read-only, ready-to-use app template), a **Docker Container** (a live running copy of that template), and a **Docker Registry** (an online storehouse where images are saved and downloaded, such as **Docker Hub**).

---

### 2. Detailed Explanation
1. **Docker Image (Read-Only App Package / Blueprint):**
   - Packs everything an app needs—base OS files (`alpine`/`ubuntu`), language runtime, app code, and startup instruction (`CMD`)—into fixed read-only layers.
   - Because image layers cannot change, multiple containers can share the exact same image layers on disk without copying files repeatedly.
2. **Docker Container (Live Running Copy):**
   - A live isolated process created from an image. Docker puts one thin **writable layer** on top for temporary runtime edits and isolates it with Linux **namespaces** and **cgroups**.
   - You can start many containers from one image (`web-1`, `web-2`), stop them, or delete them without touching the base image.
3. **Docker Registry (Online Image Store):**
   - A central library hosting versioned Docker images—like **Docker Hub**, GitHub Registry (`ghcr.io`), or AWS ECR. Developers upload using `docker push` and download using `docker pull`.
4. **Creating vs. Running a Container:**
   - You can either run `docker pull` -> `docker create` (builds container without starting) -> `docker start`, OR run **`docker run`**, which pulls, creates, sets ports, and launches the container all in **one command**!

---

### 3. Visual Relationship Diagram & Command Table

```text
[Docker Registry (Docker Hub)]
        |  (1. docker pull nginx:latest)
        v
[Local Docker Image (Read-Only Template)]
        |  (2. docker create / docker run -d -p 8080:80)
        v
[Running Docker Container (+ Writable Layer, Live App)]
```

| Part | Simple Job | Main Commands |
|---|---|---|
| **Docker Registry** | Stores and shares images online | `docker login`, `docker search`, `docker push`, `docker pull` |
| **Docker Image** | Read-only ready app blueprint | `docker images`, `docker build -t app:1.0 .`, `docker rmi` |
| **Docker Container** | Active running app instance | `docker create`, `docker run`, `docker start/stop`, `docker ps`, `docker exec`, `docker logs`, `docker rm` |

---

### 4. Step-by-Step: Creating & Running from a Pre-Built Image
Let us pull and run an **NGINX website** from Docker Hub:

```bash
# Step 1: Search and download the pre-built image from Docker Hub
docker search nginx
docker pull nginx:latest
docker images                          # Check image is saved locally

# Step 2 (Way A - Separate Create & Start):
docker create --name web-demo -p 8080:80 nginx:latest
docker start web-demo

# Step 2 (Way B - Fast 1-Step Run):
# -d = run in background | -p 8080:80 = connect PC port 8080 to container port 80
docker run -d --name web-server -p 8080:80 nginx:latest

# Step 3: Check running status, view logs, and step inside
docker ps                              # Shows running containers
docker logs -f web-server              # Watch live web logs
docker exec -it web-server bash        # Open terminal inside container

# Step 4: Turn off and clean up
docker stop web-server                 # Stop cleanly
docker rm web-server                   # Delete stopped container
```
*(Now opening `http://localhost:8080` shows the live NGINX page right away!)*

---

### 5. Advantages & DevOps Uses
- **Advantages:** Zero manual server setup, saves disk space via shared layers, guarantees identical Dev/QA/Prod environments, and supports quick rollbacks.
- **DevOps Uses:** Launching NGINX, Redis, MySQL, or Python/Node apps in 2 seconds inside local laptops and CI pipelines.

---

### 6. Exam Memory Hook
- **Flow:** **Registry (`pull`) -> Image (`create / run`) -> Running Container (`ps / logs / stop / rm`)**.
- **Top `docker run` Flags:** `-d` (background), `-p host:cont` (ports), `-e KEY=VAL` (settings), `-v vol:path` (storage), `--name` (nickname).
- Remember **`docker run` = `pull + create + start`**!""",
        "examTip": "Define Registry, Image, and Container clearly, draw **Registry -> Image -> Container**, and write exact `pull`, `create`, `start`, `run -d -p`, `ps`, `exec`, `logs`, `stop`, and `rm` commands.",
    },
    {
        "id": "devops-06",
        "unitNumber": 11,
        "topics": ["Kubernetes Architecture & Control Plane", "Orchestration Advantages"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Kubernetes orchestration? Describe the components of Kubernetes architecture and discuss its advantages.",
        "sources": [("Winter 2025", "Q.4 (a)"), ("Summer 2026", "Q.4 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Kubernetes (K8s)** is a free, open-source **container orchestration (management) system** originally built by Google. Think of it as an **autopilot captain** for containers across multiple servers: it automatically places containers onto healthy machines, spreads incoming user traffic, adds copies during busy hours, and replaces crashed containers automatically without humans logging in!

---

### 2. Detailed Explanation: Kubernetes Architecture
Kubernetes divides the cluster into a **Master Node (Control Plane / Brain)** that makes decisions, and **Worker Nodes** that run the actual containers inside Pods:

#### A. Master Node (The Brain / Control Plane)
1. **kube-apiserver (Front Gate):** The main REST doorway for the entire cluster. Every `kubectl` command and message between Master and Workers travels through the API Server.
2. **etcd (Cluster Memory Database):** A safe key–value database holding all cluster info—which Pods should run, configurations, and cluster health.
3. **kube-scheduler (Seat Assigner):** Looks at new Pods waiting for a home and picks the best Worker Node with enough free CPU and RAM.
4. **kube-controller-manager (Health Watcher):** Runs background loops watching actual cluster health vs. requested state—immediately starting replacements if any Pod dies.

#### B. Worker Nodes (Where Containers Run)
5. **kubelet (Node Helper Agent):** Sits on every Worker Node, takes instructions from the API Server, and makes sure containers on that machine stay up and healthy.
6. **Container Runtime:** The low-level container engine (`containerd`, `CRI-O`) that pulls images and runs containers inside Pods.
7. **kube-proxy (Network Traffic Guide):** Manages network rules on each Worker Node so requests find the right Pod IP and load spreads evenly.
8. **Pods:** Smallest deployable Kubernetes box wrapping one or more containers sharing one IP and storage.

---

### 3. Visual Architecture & Advantages Table

```text
+-------------------------------------------------------------------+
|                   MASTER NODE (Control Plane)                     |
|  +-----------------+   +---------+   +-----------+   +---------+  |
|  |  kube-apiserver |<->|  etcd   |   |   kube-   |   |  kube-  |  |
|  |  (Front Gate)   |   |(KV Store|   | scheduler |   |controllr|  |
|  |                 |   | Memory) |   | (Places)  |   | manager |  |
|  +--------+--------+   +---------+   +-----------+   +----+----+  |
+-----------|-----------------------------------------------|-------+
            |
   +--------+------------------------+
   v                                 v
+-------------------------------+ +-------------------------------+
|        WORKER NODE 1          | |        WORKER NODE 2          |
| [kubelet]      [kube-proxy]   | | [kubelet]      [kube-proxy]   |
| [Container Runtime:containerd]| | [Container Runtime:containerd]|
|   [Pod 1]         [Pod 2]     | |   [Pod 3]         [Pod 4]     |
+-------------------------------+ +-------------------------------+
```

| Advantage of Kubernetes | Easy Plain Meaning |
|---|---|
| **1. Smart Auto-Placement** | Packs containers onto servers with best free CPU/RAM |
| **2. Self-Healing (Auto-Fix)** | Restarts dead containers and moves work off broken servers |
| **3. Auto-Scaling (HPA)** | Adds more container copies automatically during rush hours |
| **4. Zero-Downtime Updates** | Swaps old versions gradually and lets you undo in 1 command |
| **5. Easy Load Balancing** | Uses steady `Service` names so changing Pod IPs never break apps |
| **6. Works on Every Cloud** | Same YAML runs on local Minikube, AWS, Google Cloud, and Azure |

---

### 4. Practical Scenario Walkthrough
1. A DevOps engineer runs `kubectl apply -f shop.yaml` requesting **3 copies** of the Shopping API.
2. **API Server** validates and saves `"replicas: 3"` in **etcd**.
3. **Controller Manager** & **Scheduler** place the 3 Pods across Worker Nodes 1 and 2, where **Kubelet + containerd** start them and **Kube-Proxy** routes traffic evenly.
4. If Worker Node 2 shuts down suddenly, Controller Manager detects only 1–2 Pods left and immediately rebuilds the missing Pods onto healthy Node 1—with zero downtime!

---

### 5. Advantages vs. Challenges
- **Advantages:** High uptime, self-healing resilience, elastic cloud savings, and easy GitOps automation.
- **Challenges:** Overkill for tiny 1-server hobby apps (Docker Compose is much simpler there) and has a steeper learning curve.

---

### 6. Exam Memory Hook
- **Master Node (4 Parts):** *API Server, etcd, Scheduler, Controller Manager*.
- **Worker Node (3 Parts + Pods):** *Kubelet, Kube-Proxy, Container Runtime*.
- **Top 5 Advantages:** *Self-Healing, Auto-Scaling, Rolling Updates/Undo, Traffic Balancing, Works on Any Cloud*.""",
        "examTip": "Draw **Master Node <-> Worker Nodes**, explain all 7 parts clearly, and write **5–6 simple DevOps orchestration advantages** in a table.",
    },
    {
        "id": "devops-07",
        "unitNumber": 12,
        "topics": ["Deployment Manifests", "Scaling & Self-Healing"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain how to deploy a containerized application on Kubernetes using a Deployment manifest, and how Kubernetes manages scaling and self-healing.",
        "sources": [("Winter 2025", "Q.5 (a)"), ("Summer 2026", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
In Kubernetes, a **Deployment** is a YAML control file where you declare **how many copies (replicas)** of your container app you want running, **which image version** to use, and **how updates should happen**. Rather than starting naked Pods by hand, DevOps teams submit a **Deployment manifest** (with a **Service**) so Kubernetes automatically handles app startup, **scaling**, **rolling updates**, and **self-healing** whenever anything crashes.

---

### 2. Detailed Explanation

#### A. Step-by-Step App Deployment on Kubernetes
1. **Build & Upload Container Image:** Build your app image (`docker build -t myorg/webapp:1.0 .`) and push it to Docker Hub or a private registry.
2. **Write the Deployment + Service YAML (`webapp.yaml`):**
   - `Deployment` lists `replicas`, label selectors (`app: webapp`), container image, ports, CPU/RAM limits, and health checks (`livenessProbe` / `readinessProbe`).
   - `Service` gives the Pods one steady `ClusterIP` or public `LoadBalancer` address.
3. **Send YAML to Kubernetes (`kubectl apply -f webapp.yaml`):**
   - API Server saves it in `etcd`; the Deployment creates a **ReplicaSet**; Scheduler assigns Pods to Worker Nodes; Kubelet launches containers.
4. **Verify Health:** Run `kubectl get deployments,pods,svc` to watch everything turn `Running`.

#### B. How Kubernetes Handles Scaling
5. **Manual Scaling (`kubectl scale` or YAML edit):** Change `replicas: 3` to `6` in YAML or run `kubectl scale deployment webapp --replicas=6`—Kubernetes starts 3 extra Pods across healthy nodes within seconds!
6. **Automatic Scaling (`HPA` — Horizontal Pod Autoscaler):** `kubectl autoscale` watches real CPU/RAM usage and automatically adds or removes Pods between `--min` and `--max` as user traffic rises and falls.

#### C. How Kubernetes Handles Self-Healing
7. **24/7 Watch & Fix Loop (`Actual State vs. Desired State`):**
   - **If App Freezes Inside Container:** `livenessProbe` fails, so `kubelet` automatically restarts that broken container right in place.
   - **If a Pod or Whole Server Crashes:** The ReplicaSet controller instantly spots `running (2) < desired (3)` and creates a brand-new replacement Pod on another healthy server!

---

### 3. Visual Self-Healing Loop & Complete YAML Manifest

```text
+----------------------------------+
| Deployment (Wants 3 Replicas)    |
+----------------+-----------------+
                 | manages
                 v
+----------------------------------+     [Nonstop Health Watcher]
|     ReplicaSet Controller        | <--- Compares Actual vs Desired
+-------+----------------+---------+      (Pod deleted / node crashes -> launches Pod 3!)
        |                |
        v                v
    [Pod 1]          [Pod 2]       [Pod 3 (Auto-Replaced!)]
```

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: webapp-deploy
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 1
      maxSurge: 1
  selector:
    matchLabels:
      app: webapp
  template:
    metadata:
      labels:
        app: webapp
    spec:
      containers:
        - name: webapp
          image: myorg/webapp:1.0
          ports:
            - containerPort: 8080
          resources:
            requests: { cpu: "100m", memory: "128Mi" }
            limits:   { cpu: "500m", memory: "256Mi" }
          readinessProbe:
            httpGet: { path: /ready, port: 8080 }
            initialDelaySeconds: 5
          livenessProbe:
            httpGet: { path: /health, port: 8080 }
            initialDelaySeconds: 15
---
apiVersion: v1
kind: Service
metadata:
  name: webapp-svc
spec:
  type: LoadBalancer
  selector:
    app: webapp
  ports:
    - port: 80
      targetPort: 8080
```

---

### 4. Step-by-Step Practical Commands
```bash
# 1. Deploy app + LoadBalancer Service
kubectl apply -f webapp.yaml

# 2. Check running Pods & public IP
kubectl get deployments,rs,pods,svc

# 3. Scale up manually or automatically
kubectl scale deployment webapp-deploy --replicas=5
kubectl autoscale deployment webapp-deploy --min=2 --max=10 --cpu-percent=75

# 4. Test Self-Healing: delete 1 Pod and watch K8s instantly rebuild it!
kubectl delete pod <pod-name>
kubectl get pods

# 5. Update version cleanly or undo if broken
kubectl set image deployment/webapp-deploy webapp=myorg/webapp:2.0
kubectl rollout undo deployment/webapp-deploy
```

---

### 5. Advantages & Note on Databases
- **Advantages:** Stops single-server failures, handles sudden traffic spikes automatically, supports zero-downtime updates, and keeps config clean inside Git.
- **Note:** Databases like MySQL or MongoDB need a **`StatefulSet`** + permanent storage (`PersistentVolumeClaim`) instead of a normal stateless `Deployment`.

---

### 6. Exam Memory Hook
- **Deploy 4 Steps:** Build/Push Image -> Write `Deployment` + `Service` YAML -> `kubectl apply -f` -> Check with `kubectl get pods`.
- **Scaling:** `kubectl scale` (manual) or **HPA** (`kubectl autoscale` on CPU%).
- **Self-Healing:** **`livenessProbe` + `kubelet`** fixes frozen apps; **ReplicaSet** replaces deleted Pods or dead nodes to match `replicas`.""",
        "examTip": "Include a clean `Deployment` + `Service` YAML (showing `replicas`, `livenessProbe`, `readinessProbe`), `kubectl` scale/rollout commands, and explain **Actual vs Desired self-healing**.",
    },
    {
        "id": "devops-08",
        "unitNumber": 13,
        "topics": ["Monitoring & Feedback Importance"],
        "coreRelevance": 13,
        "primaryQuestion": "Discuss the importance of Monitoring, Logging, and Continuous Feedback in a DevOps environment.",
        "sources": [("Winter 2025", "Q.5 (b)"), ("Summer 2026", "Q.5 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Monitoring, Logging, and Continuous Feedback** make up the live health-check side of the DevOps loop. **Monitoring** watches live numbers (CPU, memory, speed, errors), **Logging** saves step-by-step error text from every server and container, and **Continuous Feedback** turns those alerts and crash clues into quick fixes, automatic rollbacks, and smarter future sprint plans.

---

### 2. Detailed Explanation: 6 Reasons They Matter in DevOps

1. **Spots Crashes Fast & Cuts Fix Time (Lower MTTR):**
   - Because DevOps ships updates very often, automated alarms (**Prometheus Alertmanager**, **PagerDuty**) catch slow pages or memory spikes in seconds—often before customers even notice!
2. **Keeps Error Clues Even After Containers Vanish (Root Cause Analysis):**
   - When a Docker container or Kubernetes Pod crashes, its local files disappear. Central log systems (**ELK Stack** or **Grafana Loki**) save every error message safely in one searchable screen.
3. **Verifies New Updates & Triggers Auto-Undo:**
   - Watching the 4 Golden Signals (**Speed/Latency, Traffic, Errors, Server Load**) right after a release tells you if `v2.0` broke checkout—letting systems roll back automatically!
4. **Saves Cloud Server Money (Capacity Planning):**
   - Weekly **Grafana** graphs reveal idle oversized VMs (so you shrink them and save money) as well as growing disk usage before servers run out of space.
5. **Catches Hackers & Meets Security Audits:**
   - Saved security logs spot repeated failed logins, strange outbound traffic, and provide clean audit trails when compliance teams ask *"Who changed what?"*
6. **Feeds Real User Insights Back into Planning:**
   - Production charts show developers which buttons fail or lag in real life, guiding better tasks for the very next **Plan** sprint.

---

### 3. Visual Pipeline & Observability Tools Table

```text
[Live Apps / Docker / Kubernetes]
   |--- Live Numbers (CPU, Speed, Errors) ---> [Prometheus] ------> [Grafana Graphs & Alarms]
   |--- Text Logs (Errors, Access Traces) ---> [Logstash/Filebeat]-> [Elasticsearch + Kibana (ELK)]
   |--- Feedback Loop -----------------------> [Auto-Undo / Slack Alert / Fix in Next Sprint]
```

| Pillar | Simple Question It Answers | Popular DevOps Tools |
|---|---|---|
| **Metrics (Monitoring)** | *"Is the site fast and healthy right now?"* | **Prometheus, Grafana, Datadog, CloudWatch** |
| **Logs (Central Storage)** | *"What exact error message happened at 2:03 PM?"* | **ELK Stack (Elasticsearch, Logstash, Kibana), Loki** |
| **Tracing** | *"Which exact microservice slowed down this click?"* | **Jaeger, OpenTelemetry, Zipkin** |
| **Feedback & Alerts** | *"Who gets alerted or triggers automatic rollback?"* | **Alertmanager, PagerDuty, Slack** |

---

### 4. Practical Working Example (Auto-Catch & Fix Flow)
1. Team releases `payment-api:v3.2` to Kubernetes.
2. **Prometheus** notices HTTP `500` server errors jump from `0.1%` to `6.5%` within 30 seconds.
3. **Alertmanager** sends an urgent Slack message and triggers auto-rollback back to safe `v3.1`.
4. Developers open **Kibana** (`service:payment-api AND ERROR`), find the saved `NullPointerException` log, fix it with a unit test, and ship `v3.3` cleanly!

---

### 5. Advantages & Common Challenges
- **Advantages:** Keeps apps online 24/7, shrinks outage fix times (**MTTR**) from hours to minutes, and guides smart updates with real data instead of guesses.
- **Challenges:** Too many noisy fake alarms make teams ignore alerts ("alert fatigue"), and keeping giant noisy debug logs can raise storage costs unless rotated cleanly.

---

### 6. Exam Memory Hook
- **3 Pillars:** **Metrics** (`Prometheus + Grafana`), **Logs** (`ELK / Loki`), **Traces** (`Jaeger / OpenTelemetry`).
- **6 Benefits:** *Fast bug detection (Lower MTTR), Preserves lost container logs, Auto-validates updates, Cuts cloud waste, Security tracking, Guides next Plan sprint*.
- **4 Golden Signals:** *Latency (Speed), Traffic, Errors, Saturation (Fullness)*.""",
        "examTip": "Include all **3 pillars (Metrics, Logs, Traces)**, name **Prometheus + Grafana + ELK Stack**, and highlight **Lower MTTR + Feedback back to Plan**.",
    },
    {
        "id": "devops-09",
        "unitNumber": 4,
        "topics": ["CI Concepts & Importance", "CI/CD Pipeline Efficiency"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Continuous Integration (CI)? Explain its importance and how CI/CD pipelines improve software development efficiency.",
        "sources": [("Winter 2025", "Q.1 (a)"), ("Summer 2026", "Q.5 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Continuous Integration (CI)** is a core DevOps habit where developers save and merge small code changes into a shared repository **often (many times every day)**. Every time code is pushed, an automated pipeline immediately builds the app, runs tests, and checks code quality—catching mistakes within minutes. Combined with **Continuous Delivery/Deployment (CD)**, CI/CD pipelines help teams ship safe updates far faster with much less manual work.

---

### 2. Detailed Explanation: Why CI & CI/CD Make Teams Much Faster

1. **Stops Painful Merge Headaches ("No Integration Hell"):**
   - Old teams worked separately for weeks and tried combining code right before launch—leading to hundreds of broken conflicts. Merging small changes daily keeps everyone in sync!
2. **Catches Bugs Within Minutes (Cheaper to Fix):**
   - When automated tests fail 3 minutes after you push 20 lines of code, you still remember what you wrote and fix it right away—far cheaper than discovering bugs weeks later!
3. **Automatic Quality Checks Every Time:**
   - Every commit runs standardized unit tests, formatting linters, and security scans (`SonarQube`) automatically, removing slow manual QA bottlenecks.
4. **Much Faster Delivery to Users:**
   - Automating build, test, packaging, and deployment shrinks release time from weeks/months down to minutes or hours.
5. **Saves Developer Time:**
   - Programmers stop wasting hours manually building `.jar`/Docker files or copying files over FTP—they focus purely on writing useful features!
6. **Reliable, Repeat-Safe Deployments:**
   - Automated pipeline scripts (`Jenkinsfile`, `.github/workflows/*.yml`) build identical tested packages every single time, reducing embarrassing live server crashes.

---

### 3. Visual Pipeline Flow & Old vs. CI/CD Comparison

```text
[Dev Pushes Small Code] -> [Webhook Wakes Server] -> [Auto Compile/Build] -> [Auto Tests & Scans]
                                                                                     |
   [Live Monitoring] <--- [Auto Deploy Staging/Prod] <--- [Pack Clean Docker Image / App]
```

| Workflow Area | Old Manual Method | Automated CI/CD Pipeline |
|---|---|---|
| **When Code Merges** | Once a month (giant painful merges) | **Many times a day** (small easy merges) |
| **When Bugs Are Found** | Weeks later during manual QA testing | **2–5 minutes** after pushing code |
| **Building & Packaging** | Manual steps (*"works on my PC"*) | Consistent auto-built Docker / app packages |
| **Release Speed** | Hours of manual work & downtime | Minutes with automated safe rollouts |
| **Developer Happiness** | Boring repetitive build work | Clean instant PR feedback |

---

### 4. Practical Daily Team Example
1. A developer finishes a small discount fix on a Git branch and opens a Pull Request.
2. **CI (GitHub Actions / Jenkins)** automatically pulls the code, runs 250 automated tests (`pytest` / `JUnit`), checks code style (`SonarQube`), and blocks merging if any test fails!
3. Once merged into `main`, **CD** packs a Docker image, scans it with `Trivy`, pushes it to Docker Hub, and rolls out cleanly to Kubernetes automatically.

---

### 5. Advantages & What You Need to Succeed
- **Advantages:** Cleaner code, fewer production outages, happier developers, faster user feedback, and improved **DORA** scores (more releases, shorter wait times, fewer failures).
- **What Teams Need:** Small daily commits, reliable automated tests, and the golden rule: **if the build breaks, fix it immediately before adding new features!**

---

### 6. Exam Memory Hook
- **CI = Merge often + Auto Build + Auto Test on every push**.
- **6 Speed/Quality Wins:** *Stops merge hell, Fast 5-min bug alerts, Auto quality checks, Faster launches, Less manual boring work, Fewer live crashes*.
- **4 DORA Goals:** *Release More Often ↑, Wait Time ↓, Failures ↓, Fix Time (MTTR) ↓*.""",
        "examTip": "Contrast **old monthly merge nightmares** against **daily CI/CD automated gates**, draw the 6-step flow diagram, and cite **DORA metrics**.",
    },
    {
        "id": "devops-10",
        "unitNumber": 5,
        "topics": ["Jenkins Setup", "Jenkins Plugins Ecosystem"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain installation and configuration of Jenkins. What are Jenkins plugins and explain any five popular plugins?",
        "sources": [("Winter 2025", "Q.4 OR (b)"), ("Summer 2026", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Jenkins** is a free, popular, Java-based automation server used to run **Continuous Integration and Continuous Delivery (CI/CD)** pipelines automatically. By itself, Jenkins is a lightweight core engine—**Jenkins Plugins** (small add-on extensions) give Jenkins the power to connect with Git, build Docker containers, run tests, draw visual graphs, and deploy apps anywhere.

---

### 2. Detailed Explanation

#### A. Step-by-Step Jenkins Setup & Configuration
1. **Install Java First:** Jenkins runs on Java, so install **OpenJDK 17 or 21** (`java -version`).
2. **Install Jenkins Server:**
   - *Ubuntu/Linux:* Add the Jenkins repo key and run `sudo apt update && sudo apt install -y jenkins` (or run via Docker: `docker run -d -p 8080:8080 jenkins/jenkins:lts`).
3. **Start Jenkins Service:** Run `sudo systemctl enable --now jenkins`. Jenkins opens on port **`8080`**.
4. **Unlock the First-Time Setup Page:**
   - Visit `http://<server-ip>:8080` in your browser.
   - Copy the secret password from **`/var/lib/jenkins/secrets/initialAdminPassword`** and paste it into the setup box.
5. **Install Suggested Plugins & Make Admin User:**
   - Click **Install Suggested Plugins** (adds Git, Pipeline, JUnit, and Credentials automatically), then create your Admin username/password.
6. **Configure Tools & Passwords (`Manage Jenkins`):**
   - Go to **Manage Jenkins -> Tools** to set paths for `JDK`, `Git`, `Maven`, or `NodeJS`, and go to **Credentials** to save GitHub/Docker passwords safely.

#### B. Jenkins Plugins & 5 Popular Plugins Explained
Plugins turn plain Jenkins into a full DevOps hub via **Manage Jenkins -> Plugins**:

1. **Git Plugin:** Lets Jenkins connect to Git/GitHub/GitLab repositories—cloning code, picking branches, and starting builds automatically whenever someone pushes code.
2. **Pipeline (Workflow) Plugin:** Lets you write your entire CI/CD steps inside a versioned text file called **`Jenkinsfile`** instead of clicking around the web UI.
3. **Docker Pipeline Plugin:** Lets Jenkins build Docker images, push them to Docker Hub, or even run build steps cleanly inside temporary Docker containers.
4. **Blue Ocean Plugin:** Gives Jenkins a modern, clean visual dashboard showing pipeline stages, parallel tasks, and easy failure clicks.
5. **JUnit / SonarQube Scanner Plugin:** `JUnit` turns XML test outputs into colorful Pass/Fail charts; `SonarQube` checks source code automatically for bugs and security flaws.

---

### 3. Setup Flow & 5 Plugins Table

```text
[Install Java 17/21] -> [Install & Start Jenkins :8080] -> [Paste initialAdminPassword]
        -> [Install Suggested Plugins] -> [Create Admin Account] -> [Set Tools & Credentials]
```

| Popular Plugin | Simple Job |
|---|---|
| **Git Plugin** | Connects to Git/GitHub, pulls code & listens for push webhooks |
| **Pipeline Plugin** | Runs `Jenkinsfile` multi-stage pipelines saved right in Git |
| **Docker Pipeline** | Builds, runs, and pushes Docker images inside builds |
| **Blue Ocean** | Shows modern, colorful visual pipeline stage maps |
| **JUnit / SonarQube** | Draws test pass/fail graphs & checks code bugs automatically |

---

### 4. Practical Working Example (`Jenkinsfile` Using Plugins)
```groovy
pipeline {
    agent any
    tools { nodejs 'Node20' }
    stages {
        stage('Checkout') {
            steps { git branch: 'main', url: 'https://github.com/org/myapp.git' }
        }
        stage('Test') {
            steps { sh 'npm ci && npm test' }
            post { always { junit 'reports/junit.xml' } }
        }
        stage('Docker Build') {
            steps { sh 'docker build -t myorg/myapp:${BUILD_NUMBER} .' }
        }
    }
}
```

---

### 5. Advantages & Challenges
- **Advantages:** Over 1,800 plugins connect to virtually any software tool, completely free/open-source, and scales across Master + Agent build servers.
- **Challenges:** Updating old plugins can sometimes clash across versions, and managing your own Jenkins server takes more maintenance than cloud tools like GitHub Actions.

---

### 6. Exam Memory Hook
- **6 Setup Steps:** *Java -> Install/Start (:8080) -> Unlock (`/var/lib/jenkins/secrets/initialAdminPassword`) -> Suggested Plugins -> Admin Login -> Tools & Credentials*.
- **5 Plugins to Remember:** **Git**, **Pipeline (`Jenkinsfile`)**, **Docker Pipeline**, **Blue Ocean**, **JUnit / SonarQube**.""",
        "examTip": "Write the exact unlock password file (`/var/lib/jenkins/secrets/initialAdminPassword`), the 6 setup steps, and 5 clear plugins covering Git, Pipeline, Docker, UI, and Tests.",
    },
    {
        "id": "devops-11",
        "unitNumber": 14,
        "topics": ["DevSecOps Security Best Practices", "Compliance & Audit Automation"],
        "coreRelevance": 12,
        "primaryQuestion": "Describe key DevOps security best practices (DevSecOps), including compliance and audit automation in CI/CD pipelines.",
        "sources": [("Winter 2025", "Q.5 OR (a)"), ("Summer 2026", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**DevSecOps** (Development + Security + Operations) builds automated security checks, password protection, and audit rules **straight into every step of the CI/CD pipeline**, instead of checking security only at the very end. This idea—called **"Shifting Security Left"**—catches hackers' entry points, leaked keys, and rule violations early before code ever reaches live servers.

---

### 2. Detailed Explanation

#### A. 5 Key DevSecOps Practices
1. **Hide Passwords Safely (No Hardcoded Secrets):**
   - Never save API keys, DB passwords, or `.env` files in Git or Dockerfiles. Store them safely in **HashiCorp Vault**, **AWS Secrets Manager**, or encrypted CI Secrets, and run **Gitleaks** automatically on every push to block accidental password leaks.
2. **Scan Source Code & Libraries Early (`SAST` + `SCA`):**
   - **SAST (Source Code Scan — `SonarQube`, `Semgrep`):** Checks your own code for SQL injection or weak logic on every Pull Request.
   - **SCA (Library Check — `Snyk`, `Dependabot`):** Checks third-party `npm` / `pip` libraries for known security holes.
3. **Hardened & Scanned Containers:**
   - Build tiny Docker images running as non-root `USER`, and block any image with critical bugs using **Trivy** or **Docker Scout** (and scan YAML files with **Checkov**).
4. **Auto-Test the Running Test Site (`DAST`):**
   - Run automated attack checks like **OWASP ZAP** against your Staging site to catch login flaws, XSS, or missing security headers before production.
5. **Minimum Access Only (`RBAC`, 2FA & Protected `main`):**
   - Turn on 2FA logins, lock the `main` branch so code needs peer review + green CI tests, and give Jenkins/Kubernetes accounts only the exact permissions they need.

#### B. Automating Compliance & Audits in Pipelines
6. **Automatic Security Rules (`Policy-as-Code`):**
   - Write clear company rules as code using **Open Policy Agent (OPA)** or **Kyverno** (e.g., *"Block any Pod trying to run as `root` admin"*). The pipeline fails automatically if a rule breaks!
7. **Automatic Permanent Audit Records:**
   - CI/CD tools automatically save a tamper-proof history for every release: *who wrote the code, who approved the Pull Request, SAST/Trivy scan reports, signed image stamps (**Sigstore Cosign**), and exact deploy time*—making **ISO 27001 / SOC 2** audits effortless!
8. **Continuous Live Server Checks:**
   - Tools like **Chef InSpec** and **AWS Config** keep checking live servers for accidentally opened ports or unencrypted disks.

---

### 3. Visual Pipeline & Tools Summary

```text
[1. Push + Auth] -----> [2. Scan Code & Libs] -----> [3. Scan & Sign Container] ---> [4. Policy Gate & Live Audit]
  (Gitleaks, 2FA,         (SonarQube SAST,             (Trivy CVE Gate,              (OPA / Kyverno rules,
   Locked main)            Snyk / Dependabot)           Cosign Signature)             Vault + Permanent Logs)
```

| Security Layer | What It Protects Against | Easy Tools |
|---|---|---|
| **Secrets & Keys** | Leaked passwords in Git | **Gitleaks**, **HashiCorp Vault** |
| **Own Code & Packages** | Bugs in code (`SAST`) & `npm`/`pip` libs (`SCA`) | **SonarQube**, **Snyk**, **Dependabot** |
| **Containers & YAML** | Buggy OS packages & bad K8s files | **Trivy**, **Docker Scout**, **Checkov** |
| **Live Web App Check** | Hackers exploiting staging URL (`DAST`) | **OWASP ZAP** |
| **Rules & Audit History** | Unapproved changes & compliance checks | **OPA / Kyverno**, **Cosign**, **ELK Logs** |

---

### 4. Practical Pipeline Gate Example (`GitHub Actions`)
```yaml
- name: Block Leaked Secrets
  uses: gitleaks/gitleaks-action@v2

- name: Stop Build if Critical Container Bugs Exist
  run: trivy image --exit-code 1 --severity CRITICAL myorg/api:${{ github.sha }}

- name: Digitally Sign Approved Image
  run: cosign sign --yes myorg/api:${{ github.sha }}
```

---

### 5. Advantages & Balance
- **Advantages:** Fixes bugs cheaply before deployment, ends panic before security audits by saving reports automatically, and blocks unsafe containers from reaching users.
- **Note:** Tune failure rules sensibly (fail builds on `CRITICAL`/`HIGH` bugs first) so minor low-risk warnings don't delay urgent hotfixes.

---

### 6. Exam Memory Hook
- **Core Idea:** **"Shift Security Left"** = put security checks early inside the CI/CD pipeline.
- **5 Scan Stages:** *Secrets (**Gitleaks/Vault**) -> Code (**SonarQube**) -> Libraries (**Snyk**) -> Container (**Trivy**) -> Staging Web (**OWASP ZAP**)*.
- **Compliance Magic:** **Policy-as-Code (`OPA`)** + **Signed Images (`Cosign`)** + **Automatic CI Audit Logs**.""",
        "examTip": "Explain **Shift-Left DevSecOps**, draw the 4–5 gate pipeline with exact tools (`Gitleaks`, `SonarQube`, `Snyk`, `Trivy`, `OWASP ZAP`, `OPA`), and mention **automatic audit trails**.",
    },
    {
        "id": "devops-12",
        "unitNumber": 2,
        "topics": ["Git vs GitHub"],
        "coreRelevance": 11,
        "primaryQuestion": "Write a detailed note on GitHub. How is it different from Git?",
        "sources": [("Winter 2025", "Q.1 (b)")],
        "solution": r"""### 1. Introduction / Definition
**GitHub** is an online cloud website (started in 2008 and owned by Microsoft) built on top of **Git** to host code repositories and help software teams work together easily. While **Git** is the local tool on your computer that tracks file changes, **GitHub** gives your team shared cloud backup, **Pull Requests**, code reviews, bug Issues, and automated **GitHub Actions** pipelines.

---

### 2. Detailed Explanation of GitHub & Key Features
1. **Shared Cloud Backup (Remote Repos):** Stores your public and private Git folders safely online so any teammate can download the latest version anytime.
2. **Pull Requests (PRs) & Code Reviews:** Before merging new branch code into `main`, teammates open a Pull Request where reviewers inspect exact changed lines, leave feedback, and click *Approve*.
3. **Forks (Easy Open-Source Contributions):** Anyone can *fork* (copy) a public project to their own account, fix a bug, and submit a PR back to the original creator.
4. **Issues & Project Boards:** Built-in bug tracking, sprint to-do lists, and Kanban boards linked directly to commits (`Fixes #42`).
5. **GitHub Actions & GitHub Pages:** Runs automatic CI/CD builds/tests inside `.github/workflows/` and hosts static websites directly from repos for free via GitHub Pages.
6. **Dependabot & Security Alerts:** Warns you automatically if an imported package has a known security bug and opens a PR to update it.

---

### 3. Visual Diagram & Git vs. GitHub Table

```text
  [Your Laptop (Local)]                          [GitHub Website (Cloud)]
+---------------------------+                  +---------------------------+
| Your Project Files        |                  | Online Repo (origin)      |
| Local Git (.git history)  | === git push ==> | Pull Requests & Reviews   |
| (commit, branch, merge)   | <== git pull === | Issues & GitHub Actions   |
+---------------------------+                  +---------------------------+
```

| Difference Point | Git | GitHub |
|---|---|---|
| **What Is It?** | **Version control tool / software** | **Online cloud website/platform** built around Git |
| **Where It Runs** | Locally on **your own laptop** (CLI / GUI) | Online on **GitHub's cloud servers** (website) |
| **Main Job** | Tracks code history, commits, branches & merges | Hosts repos + adds PRs, Issues, Reviews & CI/CD |
| **Needs Internet?** | **No — works 100% offline** | **Yes** (needed for PRs, Issues, pushing & Actions) |
| **Key Tools** | `git init`, `add`, `commit`, `branch`, `merge` | Pull Requests, Forks, Issues, Actions, Dependabot |
| **Creator / Owner** | Created by **Linus Torvalds (2005)** (open-source) | Owned by **Microsoft** (free + paid tiers) |
| **Alternatives** | SVN, Mercurial | GitLab, Bitbucket |

---

### 4. Practical Teamwork Flow (Git + GitHub Together)
```bash
# 1. Local Git commands on your computer (works offline)
git clone https://github.com/team/portal.git
git checkout -b feat/login-validation
# ... edit code ...
git add .
git commit -m "Add email check on login form"

# 2. Push to GitHub website for review & CI tests
git push -u origin feat/login-validation
# -> On GitHub: Open Pull Request -> GitHub Actions passes -> Peer approves -> Merge!
```

---

### 5. Advantages & Limitations of GitHub
- **Advantages:** Smooth team code reviews, free static site hosting (**GitHub Pages**), zero-setup CI/CD (**Actions**), and huge open-source community visibility.
- **Limitations:** Needs internet for cloud collaboration, and free plans have limits on private Enterprise tools.

---

### 6. Exam Memory Hook
- **Easy Rule:** **Git = Local Tool (Offline)**; **GitHub = Cloud Website (Online + PRs, Issues, Actions)**.
- **Names to Know:** Git created by **Linus Torvalds (2005)**; GitHub owned by **Microsoft**.
- **Top 5 GitHub Features:** *Remote Hosting, Pull Requests/Reviews, Forks, Issues/Projects, GitHub Actions/Pages*.""",
        "examTip": "Explain **5 GitHub features** (PRs, Forks, Issues, Actions, Dependabot) and present a clear **7-row Git vs GitHub comparison table**.",
    },
    {
        "id": "devops-13",
        "unitNumber": 1,
        "topics": ["Benefits & Challenges"],
        "coreRelevance": 10,
        "primaryQuestion": "Discuss the benefits and challenges of implementing DevOps in an organization.",
        "sources": [("Winter 2025", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
Adopting **DevOps** changes how a company builds, tests, and runs software by uniting **Developers (Dev)** and **Operations (Ops)** into one team using automated CI/CD pipelines. While DevOps delivers huge gains in speed and stability, shifting away from separate old departments also brings real people, legacy app, and training challenges.

---

### 2. Detailed Explanation

#### A. 5 Key Benefits of DevOps
1. **Much Faster Releases:** Automated pipelines replace slow manual handoffs, letting teams ship new features and fixes in hours instead of waiting months.
2. **Higher Quality & Fewer Outages:** Small frequent updates tested automatically by CI catch mistakes early before reaching customers.
3. **Faster Bug & Crash Recovery (`Lower MTTR`):** Infrastructure-as-Code (`Ansible`/`Terraform`), tagged Docker containers, and live monitoring dashboards help fix outages in minutes.
4. **Ends "Blame Games" Between Dev and Ops:** Shared team ownership (*"you build it, you help run it"*) ends friction between Devs rushing changes and Ops trying to freeze servers.
5. **Same Setup Everywhere & Easy Scaling:** Docker and Kubernetes keep laptops, testing, and live servers identical and auto-scale smoothly under heavy traffic.

#### B. 5 Major Challenges When Implementing DevOps
1. **People Resisting Change (Cultural Silos — #1 Challenge!):** Teams used to separate departments often resist sharing tasks, blame each other on crashes, and hesitate to learn new ways.
2. **Old Monolith Apps:** Giant tangled legacy apps lacking automated tests are very hard to split into containers or push automatically without costly rewrites.
3. **Too Many Tools & Skill Gaps:** Learning Git, Jenkins, Docker, Kubernetes, Ansible, and Prometheus all at once overwhelms staff who lack DevOps training.
4. **Security & Audit Worries:** Pushing code fast without built-in DevSecOps checks can skip compliance reviews or introduce vulnerabilities.
5. **Upfront Time & Cost:** Building strong automated test suites and cloud pipelines takes budget and patience before big savings show up.

---

### 3. Visual Contrast & Benefits-vs-Challenges Table

```text
Old Separate Model:     [Dev] --(Throws ZIP file over wall)--> [QA] --> [Ops]  (Slow, finger-pointing)
Unified DevOps Model:   [One Shared Team: Plan <-> Code <-> Auto CI/CD <-> Live Monitor] (Fast & reliable)
```

| Area | DevOps Benefit | Real Challenge | Smart Fix |
|---|---|---|---|
| **Team Culture** | Shared ownership & teamwork | **Staff resistance & silos** | Leadership support & blameless reviews |
| **Old Apps** | Clean containers & microservices | Tangled legacy monoliths | Modernize gradually piece by piece |
| **Tools & Skills** | Automated end-to-end pipelines | Tool overload & training gap | Pick 1 standard tool per stage + train staff |
| **Security** | Quick rollbacks & auto-scans | Fear of rushed unsafe code | Add **DevSecOps** scans inside CI/CD |

---

### 4. Practical Company Example
Suppose a bank moves from shipping software twice a year to DevOps:
- **Challenge:** Developers feared breaking customer accounts, Ops rejected messy scripts, and manual testing took 3 days.
- **How They Solved It:** They picked **one small pilot app**, paired Devs and Ops in one squad, automated API tests in Jenkins + Docker, and shrank launch time from **6 weeks down to 2 days** before expanding company-wide.

---

### 5. Key Success Rule (`CALMS`)
Tools alone never fix bad habits—companies follow **CALMS**: **Culture**, **Automation**, **Lean** (small batches), **Measurement** (tracking metrics), and **Sharing** knowledge openly!

---

### 6. Exam Memory Hook
- **5 Benefits:** *Faster Launches, Fewer Crashes, Quick Recovery (MTTR), United Dev+Ops Team, Same Setup Everywhere*.
- **5 Challenges:** *People/Culture Resistance (#1!), Old Monolith Code, Tool Overload/Training Gap, Security Fears, Upfront Time/Cost*.
- Remember **CALMS**: *Culture, Automation, Lean, Measurement, Sharing*.""",
        "examTip": "Make clear that **cultural resistance**—not missing software tools—is the #1 DevOps hurdle, and pair every challenge with a practical fix.",
    },
    {
        "id": "devops-14",
        "unitNumber": 2,
        "topics": ["SCM Importance"],
        "coreRelevance": 10,
        "primaryQuestion": "What is Source Code Management (SCM)? Explain its importance in DevOps and software development.",
        "sources": [("Winter 2025", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Source Code Management (SCM)**—also called **Version Control** (like **Git**, Subversion, or Mercurial)—is the system that saves, tracks, organizes, and merges every change made to software code and setup files over time. In modern DevOps, SCM acts as the team's **"one true master folder"** that stores everything and automatically kicks off CI/CD pipelines on every change.

---

### 2. Detailed Explanation: 6 Reasons SCM Is Vital in DevOps

1. **Stores Code, Pipelines & Server Configs Together:**
   - Modern DevOps saves more than just Java/Python code in Git—it also tracks **Pipelines** (`Jenkinsfile`, `.github/workflows/*.yml`), **Containers** (`Dockerfile`), and **Server Configs** (`Ansible`, `Terraform`) in one versioned place!
2. **Safe Teamwork via Branches:**
   - Dozens of programmers can build different features (`feat/login`, `fix/payment`) at the same time without overwriting each other's files, then combine cleanly via Pull Requests.
3. **Starts CI/CD Pipelines Automatically:**
   - Every `git push` or Pull Request sends an instant **webhook signal** to Jenkins or GitHub Actions to run tests, build Docker images, and deploy automatically.
4. **Clear History & Accountability ("Who, What, When, Why"):**
   - Every commit logs *who* made the edit, *which exact lines* changed (`git diff`), *when*, and *why*—essential for tracking down sudden bugs and passing compliance audits.
5. **Instant Undo Button (`Rollback`):**
   - Instead of keeping messy zip backups (`project_final_FINAL2.zip`), if today's update crashes live users, you safely jump back to yesterday's working commit with `git revert`!
6. **Better Code Reviews & Team Learning:**
   - Reviewing Pull Requests before merging catches security flaws early and spreads knowledge across teammates.

---

### 3. Visual SCM-to-Pipeline Flow & Model Table

```text
[Dev A: feat/auth] ---\
                       +--> [Central Git / GitHub Repo] --(Webhook)--> [CI/CD Build & Test] --> [Live App]
[Dev B: fix/cart]  ---/     (Full History + Configs)
```

| SCM Model | How It Works | Tools | Best for DevOps? |
|---|---|---|---|
| **Centralized (CVCS)** | History sits on 1 central server only; needs network to commit | Subversion (SVN), Perforce | Slower; single point of failure |
| **Distributed (DVCS)** | Every developer gets a full local copy + syncs with cloud | **Git**, Mercurial | **Best choice!** Works offline & ultra-fast branching |

---

### 4. Practical Daily DevOps Flow
1. Developer creates a quick branch from `main`: `git switch -c feat/discount-api`.
2. Saves both the updated API code and unit tests + `Dockerfile` edits with clear commit messages.
3. Pushes to GitHub (`git push`) and opens a Pull Request—protected rules block merging until **1 peer approves** and **CI tests pass**.
4. Merging to `main` tags `v1.8` and launches automatic deployment, giving total commit-to-cloud tracking!

---

### 5. Advantages & Clean Habits
- **Advantages:** Ends messy manual zip backups, keeps code conflicts tiny, makes onboarding fast, and powers **GitOps** (managing Kubernetes straight from Git).
- **Good Habits:** Write short clear commit messages, commit small tasks often, protect `main`, and never commit passwords or `.env` files!

---

### 6. Exam Memory Hook
- **SCM = Version Control (Git)** acting as the **single source of truth**.
- **6 DevOps Roles:** *Stores Code+CI/CD+IaC, Safe parallel branches, Triggers CI/CD webhooks, Full edit history, Instant undo/rollback, Peer PR reviews*.
- Know **CVCS (SVN)** vs **DVCS (Git)**.""",
        "examTip": "Stress that DevOps SCM holds **Code + Pipelines (`Jenkinsfile`) + Server Configs (`Dockerfile`/`Ansible`)**, and serves as the **webhook trigger** for CI/CD.",
    },
    {
        "id": "devops-15",
        "unitNumber": 9,
        "topics": ["Docker Architecture"],
        "coreRelevance": 11,
        "primaryQuestion": "What is Docker? Explain its architecture and key components.",
        "sources": [("Winter 2025", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker** is a free, open-source container platform that makes it easy to pack, ship, and run apps anywhere inside lightweight containers. It works using a simple **Client–Server design**: you type short commands into the **Docker Client (`docker` CLI)**, which sends API messages to the background **Docker Daemon (`dockerd`)** that builds images, downloads files, and runs containers.

---

### 2. Detailed Explanation of Docker's Main Components
1. **Docker Client (`docker` CLI):**
   - The terminal tool where you type `docker build`, `docker pull`, or `docker run`.
   - It sends those commands via a REST API to a Docker Daemon on your laptop or on a cloud server.
2. **Docker Daemon (`dockerd`):**
   - The main background service acting as Docker's **"brain"**. It listens for API requests and handles building images, pulling/pushing, and managing containers, networks, and volumes.
3. **`containerd` & `runc` (Under-the-Hood Runners):**
   - `dockerd` hands execution down to **`containerd`** and **`runc`**, which talk directly to Linux **namespaces** and **cgroups** to start isolated container processes cleanly.
4. **Docker Host:**
   - The actual computer (laptop, Linux VM, or server) running `dockerd`, saving downloaded images, and executing containers.
5. **Docker Objects (Images, Containers, Volumes, Networks):**
   - **Images:** Read-only ready templates holding code and libraries.
   - **Containers:** Live running apps started from an image (+ thin writable top layer).
   - **Volumes:** Permanent storage folders keeping database files safe.
   - **Networks:** Virtual bridges (`bridge`, `host`, `overlay`) letting containers talk cleanly.
6. **Docker Registry:**
   - Online image storehouse (like **Docker Hub**, AWS ECR, or GitHub Registry) where teams save (`docker push`) and download (`docker pull`) images.

---

### 3. Visual Architecture Diagram & Summary Table

```text
+--------------------+      REST API       +-------------------------------------------+
|   Docker Client    | ==================> |               Docker Host                 |
|   (docker CLI)     |                     |  +-------------------------------------+  |
| - docker build     |                     |  |       Docker Daemon (dockerd)       |  |
| - docker pull      |                     |  +-------------------------------------+  |
| - docker run       |                     |  |         containerd  /  runc         |  |
+--------------------+                     |  +------------------+------------------+  |
                                           |  | Images           | Containers       |  |
                                           |  | [ubuntu][nginx]  | [c1] [c2] [c3]   |  |
                                           |  | Networks / Volumes                  |  |
                                           |  +------------------|------------------+  |
                                           +---------------------|---------------------+
                                                                 | push / pull
                                                                 v
                                           +-------------------------------------------+
                                           |      Docker Registry (Docker Hub)         |
                                           +-------------------------------------------+
```

| Part | Simple Responsibility |
|---|---|
| **Docker Client** | Takes CLI commands and talks to `dockerd` over REST API |
| **Docker Daemon (`dockerd`)** | Manages images, containers, networks, volumes & API calls |
| **`containerd` / `runc`** | Low-level engines creating Linux namespaces/cgroups & running containers |
| **Docker Registry** | Online storage shop for saving and sharing images |

---

### 4. Step-by-Step Workflow (`Build -> Pull -> Run`)
1. **`docker build -t web:1.0 .`:** Client sends your folder + `Dockerfile` to `dockerd`, which packs it layer-by-layer into image `web:1.0`.
2. **`docker pull redis:alpine`:** Client asks `dockerd` for `redis`; if missing locally, `dockerd` downloads it from Docker Hub.
3. **`docker run -d -p 6379:6379 redis:alpine`:** `dockerd` calls `containerd`/`runc` to create a container, hook up virtual networking, and launch Redis in 1 second!

---

### 5. Advantages & DevOps Benefits
- **Advantages:** Works identically across laptops and cloud servers, starts in seconds, shares image layers cleanly, and connects smoothly with Jenkins, GitHub Actions, and Kubernetes.

---

### 6. Exam Memory Hook
- **Design Pattern:** **Client–Server** (`Docker CLI` -> REST API -> `dockerd` -> `containerd/runc` <-> `Registry`).
- **4 Core Objects:** *Images, Containers, Volumes, Networks*.
- **3 Workflows:** `docker build`, `docker pull`, `docker run`.""",
        "examTip": "Draw the **Client -> Host (`dockerd` + `containerd/runc` + Images/Containers) <-> Registry** diagram and walk through `build`, `pull`, and `run`.",
    },
    {
        "id": "devops-16",
        "unitNumber": 6,
        "topics": ["Automated Testing Jobs", "Jenkins Pipeline Triggers"],
        "coreRelevance": 10,
        "primaryQuestion": "Write a step-by-step process to configure a Jenkins job for automated testing.",
        "sources": [("Winter 2025", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
Setting up an **automated testing job in Jenkins** means Jenkins watches your Git repository, pulls every new code push automatically, runs your test suite (**JUnit, PyTest, Jest, or Selenium**), and shows clear Pass/Fail reports or Slack alerts—catching broken code before it gets merged.

---

### 2. Step-by-Step Jenkins Job Configuration Process

1. **Step 1 — Check Needed Plugins & Tools:**
   - Open **Manage Jenkins -> Plugins** and confirm **Git Plugin**, **JUnit Plugin** (for test charts), and your language plugin (Maven/NodeJS) are installed.
   - Under **Manage Jenkins -> Tools**, verify paths for `JDK`, `Maven`, `Git`, or `NodeJS`.
2. **Step 2 — Make a New Jenkins Job:**
   - Click **+ New Item** on the Dashboard, type a job name (e.g., `shop-auto-tests`), pick **Freestyle project** (or **Pipeline** for a `Jenkinsfile`), and press **OK**.
3. **Step 3 — Connect Git (`Source Code Management`):**
   - Select **Git**, paste your repo link (`https://github.com/org/app.git`), pick login credentials if private, and enter your branch (`*/main`).
4. **Step 4 — Set Auto-Triggers (`Build Triggers`):**
   - Choose **GitHub hook trigger for GITScm polling** (starts instantly when someone pushes to GitHub), OR pick **Poll SCM** with cron timing like `H/5 * * * *` (checks Git every 5 minutes).
5. **Step 5 — Add Your Test Commands (`Build Steps`):**
   - Click **Add build step -> Execute shell** (Linux) or **Execute Windows batch command**, and enter commands that run tests AND save an XML report:
     ```bash
     pip install -r requirements.txt
     pytest --junitxml=test-reports/results.xml
     ```
     *(Java/Maven uses `mvn clean test`; Node uses `npm ci && npm test`.)*
6. **Step 6 — Publish Reports & Alerts (`Post-build Actions`):**
   - Select **Publish JUnit test result report** and point it to `test-reports/*.xml` so Jenkins draws colorful Pass/Fail trend graphs.
   - Optionally add **E-mail Notification** or **Slack** to alert teammates immediately on failures.
7. **Step 7 — Save & Test Run:**
   - Click **Save**, click **Build Now**, watch live progress in **Console Output**, and inspect the **Test Result Trend** graph!

---

### 3. Visual Job Flow & Quick Section Reference

```text
[Git Push / Webhook] -> [Jenkins Wakes Up] -> [Clones Git Code]
   -> [Runs Tests + Saves JUnit XML] -> [Draws Trend Graph & Alerts Team]
```

| Jenkins UI Section | What You Set Here | Why |
|---|---|---|
| **Source Code Management** | Git URL + Branch (`*/main`) + Credentials | Downloads fresh code cleanly |
| **Build Triggers** | Webhook or `Poll SCM (H/5 * * * *)` | Starts tests automatically on push |
| **Build Steps** | `mvn test` or `pytest --junitxml=...` | Compiles and runs automated tests |
| **Post-build Actions** | `Publish JUnit report` + Slack/Email | Draws trend charts & alerts devs |

---

### 4. Pipeline-as-Code (`Jenkinsfile`) Example
```groovy
pipeline {
    agent any
    triggers {
        pollSCM('H/5 * * * *')
    }
    stages {
        stage('Checkout') {
            steps { git branch: 'main', url: 'https://github.com/org/python-api.git' }
        }
        stage('Install & Automated Tests') {
            steps {
                sh 'python -m pip install -r requirements.txt'
                sh 'pytest --junitxml=reports/junit.xml'
            }
        }
    }
    post {
        always {
            junit 'reports/*.xml'
        }
        failure {
            echo 'Tests failed! Alerting developers.'
        }
    }
}
```

---

### 5. Advantages & Best Tips
- **Advantages:** Stops bad code right away, keeps historical pass/fail charts, removes manual QA testing waits, and uses consistent clean test steps.
- **Tips:** Prefer **Webhooks** over constant polling to save server CPU, and keep test suites quick (<10 mins) so developers get fast answers!

---

### 6. Exam Memory Hook
- **7 Exact UI Steps:** *Plugins/Tools -> New Item -> SCM (Git) -> Triggers (Webhook/Poll) -> Build Steps (Tests + XML) -> Post-Build (JUnit + Alerts) -> Save & Build Now*.
- Always output **XML test reports** (`--junitxml`) so Jenkins plots the **Test Result Trend** graph!""",
        "examTip": "Walk through the exact Jenkins sections (**New Item -> SCM -> Build Triggers -> Build Steps -> Post-Build JUnit Report**) and show a short `Jenkinsfile`.",
    },
    {
        "id": "devops-17",
        "unitNumber": 13,
        "topics": ["ELK Stack Architecture"],
        "coreRelevance": 10,
        "primaryQuestion": "Discuss the ELK stack architecture for centralized logging and monitoring.",
        "sources": [("Winter 2025", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
The **ELK Stack** (often called the **Elastic Stack** when paired with **Beats**) is the most popular free, open-source platform for **collecting, cleaning, storing, and searching logs** from all your servers and containers in one central place. It joins four tools together: **Beats** (log collectors), **Logstash** (log cleaner/formatter), **Elasticsearch** (fast search database), and **Kibana** (visual dashboard).

---

### 2. Detailed Explanation of ELK Components

1. **Beats (`Filebeat` / `Metricbeat` — Lightweight Collectors):**
   - Tiny helper agents installed on servers or Kubernetes nodes. `Filebeat` watches app/Docker log files (`stdout`), while `Metricbeat` gathers CPU/RAM stats and forwards them onward.
2. **Logstash (Clean, Parse & Format — ETL Pipeline):**
   - Takes messy raw text log lines and turns them into tidy **JSON data** across three simple steps:
     - **Input:** Receives logs from Filebeat, Kafka, or HTTP.
     - **Filter:** Uses **Grok patterns** to slice messy log lines into clean searchable fields (`ip`, `status`, `timestamp`) and drops junk lines.
     - **Output:** Sends clean JSON records to Elasticsearch.
3. **Elasticsearch (Save, Index & Fast Search):**
   - A fast, distributed NoSQL search engine built on **Apache Lucene**.
   - Stores logs as JSON files across multiple **shards** with backup copies, letting you search millions of log lines in milliseconds!
4. **Kibana (View Charts, Search & Alert):**
   - A user-friendly web dashboard sitting on top of Elasticsearch.
   - DevOps teams use **Kibana** to search errors (`status:500`), draw live traffic/error graphs, spot sudden spikes, and send Slack/email alarms.

---

### 3. Visual ELK Pipeline & Summary Table

```text
+--------------------+     +-----------------------+     +-------------------+     +------------------+
| Apps / Docker /    | --> | Logstash (Cleaner)    | --> |   Elasticsearch   | --> |     Kibana       |
| Filebeat / Beats   |     | [Input->Filter->Out]  |     | (Fast Search DB   |     | (Web Charts,     |
| (Collectors)       |     | (Grok JSON Parsing)   |     |  JSON Indexing)   |     |  Search & Alerts)|
+--------------------+     +-----------------------+     +-------------------+     +------------------+
```

| ELK Tool | Simple Job | What Goes In -> Comes Out |
|---|---|---|
| **Beats (`Filebeat`)** | Tiny collector reading server/container logs | Raw log files -> forwarded to Logstash |
| **Logstash** | Cleans and splits logs using **Grok** filters | Messy raw text -> tidy JSON fields |
| **Elasticsearch** | Saves & indexes JSON across cluster shards | Tidy JSON -> fast millisecond searches |
| **Kibana** | Browser UI for graphs, searching & alarms | Search queries -> live visual dashboards |

---

### 4. Practical Working Example (`logstash.conf`)
Suppose NGINX web containers emit text logs. Filebeat sends them to Logstash to format cleanly:
```text
input {
  beats { port => 5044 }
}
filter {
  grok {
    match => { "message" => "%{COMBINEDAPACHELOG}" }
  }
  date {
    match => [ "timestamp", "dd/MMM/yyyy:HH:mm:ss Z" ]
  }
}
output {
  elasticsearch {
    hosts => ["http://elasticsearch:9200"]
    index => "nginx-logs-%{+YYYY.MM.dd}"
  }
}
```
Then you open **Kibana (`http://localhost:5601`)** and filter `response >= 500` to find crashing API routes across 50 containers in 2 seconds!

---

### 5. Advantages & Challenges
- **Advantages:** Keeps logs safe even if containers die and disappear, searches terabytes in milliseconds, scales across many servers, and provides clean graphs for non-coders too.
- **Challenges:** Elasticsearch and Logstash use lots of Java RAM at big scale, and old logs must be auto-deleted after 30–90 days (**Index Lifecycle Management**) so disks don't fill up.

---

### 6. Exam Memory Hook
- **ELK = Elasticsearch + Logstash + Kibana** (+ **Beats** collectors).
- **Order:** `Filebeat (Collect)` -> `Logstash (Input / Filter-Grok / Output)` -> `Elasticsearch (Store & Search)` -> `Kibana (Graphs & Alerts)`.
- Remember Logstash's **3 steps**: *Input -> Filter -> Output*.""",
        "examTip": "Draw the 4-box pipeline (`Filebeat -> Logstash [Input/Filter/Output] -> Elasticsearch -> Kibana`) and mention **Grok JSON parsing**.",
    },
    {
        "id": "devops-18",
        "unitNumber": 1,
        "topics": ["DevOps Objectives"],
        "coreRelevance": 10,
        "primaryQuestion": "Define DevOps. What are its key objectives in modern software development?",
        "sources": [("Summer 2026", "Q.1 (a)")],
        "solution": r"""### 1. Introduction / Definition
**DevOps** (short for **Development** + **Operations**) is a teamwork **culture, set of habits, and automated tools** that brings software developers (Dev), testers (QA), and server admins (Ops) together across the whole software journey. Its main aim is to help teams build, test, and ship better, safer software much faster without stress or finger-pointing.

---

### 2. Detailed Explanation: 6 Key Objectives of DevOps

1. **Launch Updates Faster & More Often:**
   - Replace slow manual release checklists with automated CI/CD pipelines so customers receive new features and bug fixes rapidly.
2. **Cut Wait Time From Code to Live (`Shorten Lead Time`):**
   - Shrink the time from typing `git commit` to live production down from weeks to minutes using automated tests, Docker, and cloud deploys.
3. **Fewer Bugs & Live Crashes (`Higher Quality`):**
   - Run automated tests and security checks (**DevSecOps**) on every single commit so bugs are stopped long before users see them.
4. **Fix Outages Quickly (`Lower MTTR`):**
   - Recover fast from failures using 1-click container rollbacks, automated Infrastructure-as-Code (`Ansible`), and real-time alarms (`Prometheus`, `ELK`).
5. **End Dev vs. Ops Walls (`Team Collaboration`):**
   - Replace *"not my job"* attitudes (where Devs rush code and Ops guard servers) with shared responsibility and blameless reviews.
6. **Same Environment Everywhere & Auto-Scaling:**
   - Kill *"worked on my laptop"* problems using Docker containers and scale smoothly on Kubernetes when traffic jumps.

---

### 3. Visual Team Shift & 4 DORA Goals Table

```text
Old Separate Teams:  [Dev] --(Manual Files)--> [QA] --(Tickets)--> [Ops]  (Slow + Blame)
DevOps Teamwork:     [One Shared Team: Plan -> Code -> Auto CI/CD -> Run -> Watch]
```

| DORA Goal | Simple Meaning | Tools That Help |
|---|---|---|
| **1. Deploy Frequency** | Release updates more often safely | GitHub Actions, Jenkins, CD |
| **2. Lead Time** | Fast trip from commit to live users | Auto tests, Docker, Kubernetes |
| **3. Failure Rate** | Fewer broken updates reaching users | CI test gates, SAST/Trivy, Canary releases |
| **4. Fix Time (`MTTR`)** | Fast recovery when something breaks | Prometheus/ELK alerts, `kubectl rollout undo` |

---

### 4. Real-World Contrast Example
- **Before DevOps:** A shopping company ships once every 3 months over a stressful weekend shutdown—merging 90 days of code causes 48 hours of broken-cart bug hunts.
- **With DevOps Goals Applied:** Small daily commits flow through automated Jenkins tests, Docker images, and zero-downtime Kubernetes rollouts in 8 minutes—cutting outages by over 70%!

---

### 5. Key Success Tip
- **Tools Are Not Enough:** DevOps is **People + Process + Tools**. Simply buying Docker or Jenkins without teamwork, automated tests, and open communication won't magically speed up a team.

---

### 6. Exam Memory Hook
- **Definition:** Uniting **Dev + Ops** through **team culture + automation** across the full lifecycle.
- **6 Objectives:** *Faster releases, Shorter wait time, Fewer bugs, Fast crash fix (MTTR), Teamwork over walls, Consistent scalable setup*.
- **4 DORA Goals:** *Release More Often ↑, Wait Time ↓, Crash Rate ↓, Fix Time (MTTR) ↓*.""",
        "examTip": "Define DevOps as **Culture + Practices + Automation** (not just tools), and tie the 6 objectives clearly to the **4 DORA metrics**.",
    },
    {
        "id": "devops-19",
        "unitNumber": 1,
        "topics": ["DevOps Lifecycle"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain the DevOps lifecycle and describe the major stages involved in it.",
        "sources": [("Summer 2026", "Q.1 (b)")],
        "solution": r"""### 1. Introduction / Definition
The **DevOps Lifecycle** is an endless **infinity loop** made up of **8 connected stages**: **Plan, Code, Build, Test** on the Development side, and **Release, Deploy, Operate, Monitor** on the Operations side. Unlike old one-way processes that stopped after launch, live user data from **Monitor** feeds straight back into **Plan** to make the next update even better!

---

### 2. Detailed Explanation of the 8 Stages

1. **Stage 1 — Plan:**
   - Teams talk with users and product owners to agree on features, bug fixes, and sprint tasks.
   - *Tools:* Jira, GitHub Projects, Trello.
2. **Stage 2 — Code:**
   - Programmers write app code, automated tests, and server setup scripts (`Dockerfile`, `Ansible`), reviewing each other's changes via Pull Requests.
   - *Tools:* Git, GitHub, GitLab, VS Code.
3. **Stage 3 — Build:**
   - Code is compiled, external packages are downloaded, and everything gets packed into a runnable app or Docker image automatically.
   - *Tools:* Maven, Gradle, npm, Docker, GitHub Actions.
4. **Stage 4 — Test (Continuous Testing):**
   - Automated unit, API, browser, load, and security tests check that nothing broke before shipping.
   - *Tools:* JUnit, PyTest, Selenium, SonarQube, Trivy.
5. **Stage 5 — Release:**
   - Tested images are tagged with version numbers (e.g., `v2.4`), signed, approved (in Continuous Delivery), and saved in a registry ready to go live.
   - *Tools:* Jenkins, GitHub Actions, Docker Hub, Artifactory.
6. **Stage 6 — Deploy:**
   - Automated scripts launch the new version onto testing or live cloud servers smoothly without turning the website off.
   - *Tools:* Kubernetes, Ansible, Terraform, Helm, ArgoCD.
7. **Stage 7 — Operate:**
   - Keeps live servers healthy 24/7—balancing user traffic, auto-scaling when busy, and keeping backups safe.
   - *Tools:* Kubernetes, AWS / Azure / GCP, NGINX.
8. **Stage 8 — Monitor (Feedback):**
   - Watches server speed, logs, and errors nonstop. If trouble starts, alerts fire right away and real insights flow back to **Stage 1 (Plan)**!
   - *Tools:* Prometheus, Grafana, ELK Stack.

---

### 3. Visual Infinity Loop & Stage-Tool Table

```text
         +--- [1. PLAN] ---> [2. CODE] ---> [3. BUILD] ---+
         |                                                v
  [8. MONITOR]                                        [4. TEST]
         ^                                                |
         |                                                v
         +--- [7. OPERATE] <-- [6. DEPLOY] <-- [5. RELEASE]
    (Continuous Feedback connects Monitor straight back to Plan!)
```

| Stage | Loop Side | Simple Job | Tools Used |
|---|---|---|---|
| **1. Plan** | Dev (Left) | Plan tasks & sprint features | Jira, GitHub Issues |
| **2. Code** | Dev (Left) | Write & review versioned code | Git, GitHub, GitLab |
| **3. Build** | Dev (Left) | Compile & pack Docker images | Maven, Docker |
| **4. Test** | Dev (Left) | Auto-run unit, UI & security tests | JUnit, PyTest, Selenium, SonarQube |
| **5. Release** | Ops (Right) | Tag & store verified versions | Jenkins, Docker Hub |
| **6. Deploy** | Ops (Right) | Auto-launch with zero downtime | Kubernetes, Ansible, Terraform |
| **7. Operate** | Ops (Right) | Keep live cluster scaling & healthy | Kubernetes, AWS/Azure |
| **8. Monitor** | Ops (Right) | Watch logs/graphs & send feedback | Prometheus, Grafana, ELK |

---

### 4. Step-by-Step Real-Life Example (UPI Payment Feature)
1. Team adds *"Add UPI QR Pay"* in **Jira (Plan)**.
2. Developer writes code on a Git branch and opens a PR (**Code**).
3. **Jenkins** builds the Docker image (**Build**) and runs PyTest + Trivy security scans (**Test**).
4. Clean image `pay:v2.4` is pushed to Docker Hub (**Release**).
5. **Kubernetes** swaps live Pods cleanly (**Deploy**) and scales them during evening rush hour (**Operate**).
6. **Prometheus + Grafana** spot slow QR response times on Android and send feedback for the next sprint (**Monitor -> Plan**).

---

### 5. Main Benefit
- **Why the Loop Works:** Ends slow waiting between teams, traps bugs at every step, and turns real user feedback into instant improvements.

---

### 6. Exam Memory Hook
- **8 Exact Stages:** **Plan -> Code -> Build -> Test -> Release -> Deploy -> Operate -> Monitor**.
- **Left Half (Dev):** Plan, Code, Build, Test | **Right Half (Ops):** Release, Deploy, Operate, Monitor.
- Always draw the **Infinity Loop** showing **Monitor looping back to Plan** and list 1–2 tools per stage!""",
        "examTip": "Draw the **8-stage Infinity Loop** (`Plan -> Code -> Build -> Test -> Release -> Deploy -> Operate -> Monitor`) and fill a neat table with 1–2 tools per stage.",
    },
    {
        "id": "devops-20",
        "unitNumber": 2,
        "topics": ["Branching, Merging & Conflict Resolution"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain branching, merging, and conflict resolution in Git with examples.",
        "sources": [("Summer 2026", "Q.2 (b)")],
        "solution": r"""### 1. Introduction / Definition
In **Git**, **branching** lets you split off a safe private workspace from the main codebase so you can build new features or fix bugs without breaking live code. **Merging** combines completed work from one branch back into another (like `main`), while **conflict resolution** means manually deciding which edit to keep whenever two branches changed the **exact same lines** of a file.

---

### 2. Detailed Explanation

#### A. Branching in Git
1. **Why Git Branches Are Super Fast:** Unlike old tools that copy whole folders, a Git branch is just a tiny label pointing to one commit—so making or switching branches takes milliseconds!
2. **Popular Team Branch Workflows:** **GitHub Flow** (`main` + short feature branches merged via PRs) and **GitFlow** (`main`, `develop`, `feature/*`, `hotfix/*`).

#### B. Two Ways Git Merges Branches
3. **Fast-Forward Merge:** Happens when `main` stayed completely untouched while you worked on your feature branch. Git simply slides the `main` pointer forward cleanly—no extra merge commit needed!
4. **Three-Way Merge:** Happens when *both* `main` and your feature branch got new commits separately. Git finds their last shared point, blends both changes together, and saves a new **Merge Commit** joining both paths.

#### C. Resolving Merge Conflicts
5. **When Conflicts Happen:** If you edited line 10 of `config.js` on your branch AND someone else also edited line 10 on `main`, Git pauses and asks you to choose!
6. **4 Easy Steps to Fix a Conflict:** Open the file -> look for `<<<<<<<`, `=======`, `>>>>>>>` markers -> keep the right final code and delete those marker lines -> run `git add` and `git commit`!

---

### 3. Visual Merge Graphs & Cheat Sheet Table

```text
Fast-Forward Merge:               Three-Way Merge (Both Changed):
C0 --- C1 --- C2 (main)           C0 --- C1 --- C3 (main)
              \                           \          \
               C3 --- C4 (feat)            C2 --- C4 (feat) ---> [M: Merge Commit]
(main simply moves forward to C4)
```

| Action | Git Command | What It Does |
|---|---|---|
| **Make & Switch Branch** | `git switch -c feat-x` | Creates new branch and moves to it |
| **Merge into `main`** | `git switch main && git merge feat-x` | Joins `feat-x` commits into `main` |
| **Cancel Messy Merge** | `git merge --abort` | Stops merge and resets back safely |
| **Finish Conflict Fix** | `git add <file> && git commit` | Saves resolved file and finishes merge |

---

### 4. Step-by-Step Working Example (Branch -> Merge -> Fix Conflict)

1. **Create a branch & change port to `9000`:**
   ```bash
   git switch -c feature-port
   # Edit config.js: const PORT = 9000;
   git commit -am "Change port to 9000"
   ```
2. **Meanwhile someone changes the same line on `main` to `8080` and you merge:**
   ```bash
   git switch main
   git merge feature-port
   # Output: CONFLICT (content): Merge conflict in config.js
   ```
3. **Open `config.js` & Clean Up the Conflict Markers:**
   ```javascript
   <<<<<<< HEAD
   const PORT = 8080;
   =======
   const PORT = 9000;
   >>>>>>> feature-port
   ```
   Edit the file so only `const PORT = 9000;` stays, and **delete all `<<<<<<<`, `=======`, `>>>>>>>` lines**.
4. **Save & Clean Up:**
   ```bash
   git status
   git add config.js
   git commit -m "Keep PORT 9000 from feature-port"
   git branch -d feature-port
   ```

---

### 5. Advantages & Good Habits
- **Advantages:** Keeps live `main` safe while teammates build in parallel, and preserves clear commit history.
- **Good Habits:** Keep branches small and short-lived, pull updates from `main` often so conflicts stay tiny, and protect `main` behind PR checks!

---

### 6. Exam Memory Hook
- **2 Merges:** **Fast-Forward** (straight line, no merge commit) vs **Three-Way Merge** (both changed, creates Merge Commit).
- **Conflict Markers:** `<<<<<<< HEAD` | `=======` | `>>>>>>> branch-name`.
- **4-Step Fix:** `git merge` (conflict) -> edit & delete marker lines -> `git add` -> `git commit`.""",
        "examTip": "Draw **Fast-Forward vs Three-Way Merge** commit graphs, show the `<<<<<<<` / `=======` / `>>>>>>>` conflict block, and write `git add` + `git commit`.",
    },
    {
        "id": "devops-21",
        "unitNumber": 10,
        "topics": ["Dockerfile Purpose & Instructions"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain the purpose and structure of a Dockerfile. How does it help in automating the image creation process?",
        "sources": [("Summer 2026", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
A **`Dockerfile`** is a plain-text recipe file containing step-by-step instructions that **Docker** reads from top to bottom to build a clean, repeatable **Docker Image** automatically. In simple terms, if a Docker image is a ready-to-eat packaged meal, the `Dockerfile` is the exact **written recipe** anyone can run to cook the exact same image every time.

---

### 2. Detailed Explanation

#### A. How a `Dockerfile` Is Built
1. **Top-to-Bottom Stacked Layers:** Docker runs each line in order (`FROM`, `COPY`, `RUN`), turning each step into a saved read-only layer stacked on the previous one.
2. **Main `Dockerfile` Keywords You Must Know:**
   - **`FROM`:** Always the first line; picks your starting base image (`python:3.12-alpine`, `node:20-slim`).
   - **`WORKDIR`:** Sets the active working folder inside the container (e.g., `/app`).
   - **`COPY` / `ADD`:** Copies your code and dependency files from your laptop into the image (`COPY` is preferred for normal files; `ADD` can also unzip `.tar` archives).
   - **`RUN`:** Runs setup commands **while building the image** (installing libraries like `pip install` or `npm ci`).
   - **`ENV` & `EXPOSE`:** Sets default config variables (`PORT=5000`) and documents which port the app listens on.
   - **`CMD` vs. `ENTRYPOINT`:** Sets the command that runs **when the container starts up** (`CMD` can be changed easily from `docker run`; `ENTRYPOINT` locks in the main program).

#### B. How `Dockerfile` Automates Image Creation
3. **One Command Replaces Manual Setup (`docker build`):** Instead of following 15-page setup docs on every server, one `docker build` command builds the exact same image automatically on laptops, Jenkins, and GitHub Actions.
4. **Fast Caching (`Order Matters!`):** Docker remembers unchanged layers. If you put `COPY requirements.txt` + `RUN pip install` *before* `COPY . .`, changing 1 line of code skips re-downloading libraries and rebuilds in seconds!
5. **Tracked in Git:** Saved right beside your app code so teammates review environment changes cleanly.

---

### 3. Layer Diagram & Keyword Reference Table

```text
+-----------------------------------+
| Layer 4: CMD ["python", "app.py"] |  <- Runs when container STARTS
+-----------------------------------+
| Layer 3: COPY . .                 |  <- Your app source code
+-----------------------------------+
| Layer 2: RUN pip install -r reqs  |  <- Saved libraries (cached!)
+-----------------------------------+
| Layer 1: FROM python:3.12-alpine  |  <- Small base Linux + Python
+-----------------------------------+
```

| Keyword | Runs When? | Simple Purpose | Quick Example |
|---|---|---|---|
| **`FROM`** | Build time | Picks base OS / language | `FROM node:20-alpine` |
| **`WORKDIR`** | Build/Start | Sets current folder inside image | `WORKDIR /app` |
| **`COPY`** | Build time | Copies files from PC into image | `COPY package*.json ./` |
| **`RUN`** | Build time | Runs install or compile command | `RUN npm ci --only=production` |
| **`ENV` / `EXPOSE`** | Runtime | Default settings / documents port | `ENV PORT=3000` / `EXPOSE 3000` |
| **`USER`** | Runtime | Runs safely without root admin | `USER appuser` |
| **`CMD` / `ENTRYPOINT`** | Container Start | Starts the actual app | `CMD ["node", "server.js"]` |

---

### 4. Practical Working Example (Python Flask App)
```dockerfile
# 1. Pick tiny Python base image
FROM python:3.12-alpine

# 2. Set folder inside container
WORKDIR /app

# 3. Copy & install packages first (fast cache!)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy app code & switch to safe non-root user
COPY . .
RUN adduser -D appuser
USER appuser

# 5. Set defaults, port & startup command
ENV FLASK_ENV=production
EXPOSE 5000
CMD ["python", "app.py"]
```
**Build & Launch:**
```bash
docker build -t flask-api:1.0 .
docker run -d -p 5000:5000 flask-api:1.0
```

---

### 5. Advantages & Good Habits
- **Advantages:** Identical repeatable images, super fast CI/CD automation, tracked history in Git, and easy sharing on Docker Hub.
- **Good Habits:** Always add a `.dockerignore` file (skipping `.git`, `node_modules`), install libraries before copying app code for fast caching, and use `USER appuser` for safety.

---

### 6. Exam Memory Hook
- **`Dockerfile` = Written text recipe** that builds a Docker Image automatically top-to-bottom.
- **7 Core Words:** `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV`, `EXPOSE`, `CMD` (+ `USER`).
- **Key Difference:** **`RUN`** runs during **Image Build**; **`CMD`/`ENTRYPOINT`** runs at **Container Start**!""",
        "examTip": "Write a neat `Dockerfile` placing `COPY requirements.txt` before `COPY . .` (explaining layer caching) and contrast `RUN` (build time) vs `CMD` (start time).",
    },
    {
        "id": "devops-22",
        "unitNumber": 10,
        "topics": ["Docker Compose Multi-Container Apps"],
        "coreRelevance": 11,
        "primaryQuestion": "How do you create a Docker Compose file to define and run a multi-container web application? Explain the key elements used in the file.",
        "sources": [("Summer 2026", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker Compose** is a tool for defining, linking, and running **multi-container web apps** (apps made of separate frontend/backend, cache, and database containers) using one clean YAML file named **`docker-compose.yml`**. Instead of managing separate `docker run`, network, and storage commands one by one, one command (`docker compose up -d`) brings the whole app up together!

---

### 2. Detailed Explanation of Key `docker-compose.yml` Elements

1. **`services:` (Your Containers):** Lists every container in the app (such as `web`, `db`, `redis`) as separate named blocks.
2. **`build:` or `image:`:** Tells Compose either to build your own local `Dockerfile` (`build: ./web`) or download a ready image from Docker Hub (`image: postgres:16-alpine`).
3. **`ports:`:** Connects your laptop port to the container port (`"8000:8000"`) so you can visit the site in a browser.
4. **`environment:` / `env_file:`:** Injects DB passwords, hostnames (`DB_HOST: db`), and app settings safely without editing source code.
5. **`depends_on:`:** Makes sure the database starts up *before* the web server tries connecting to it.
6. **`volumes:`:** Attaches a permanent named folder (`pg_data:/var/lib/postgresql/data`) so database records survive container restarts or deletions.
7. **`networks:`:** Connects services on a private virtual bridge network where Compose's built-in DNS lets `web` talk to `db` simply using the service name **`db`**!

---

### 3. Visual Architecture & Complete Multi-Container `docker-compose.yml`

```text
+-------------------------------------------------------------------+
|                   Compose Network: app-network                    |
|                                                                   |
|  [Browser :8000] --> [web (App Container)] --calls "db"--> [db]   |
|                                                             |     |
|                                               [Volume: pg_data]   |
+-------------------------------------------------------------------+
```

```yaml
version: "3.8"

services:
  web:
    build:
      context: ./web
      dockerfile: Dockerfile
    container_name: portal-web
    ports:
      - "8000:8000"
    environment:
      APP_ENV: production
      DB_HOST: db
      DB_PORT: "5432"
      DB_NAME: portaldb
    depends_on:
      - db
    networks:
      - app-network
    restart: unless-stopped

  db:
    image: postgres:16-alpine
    container_name: portal-postgres
    environment:
      POSTGRES_DB: portaldb
      POSTGRES_USER: admin
      POSTGRES_PASSWORD: secret
    volumes:
      - pg_data:/var/lib/postgresql/data
    networks:
      - app-network

volumes:
  pg_data:

networks:
  app-network:
    driver: bridge
```

---

### 4. Step-by-Step Commands to Run It
```bash
# 1. Build web image, create network/volume, and start all containers in background
docker compose up -d --build

# 2. Check container health and read logs
docker compose ps
docker compose logs -f web

# 3. Run database setup inside the running web container
docker compose exec web python manage.py migrate

# 4. Stop and remove containers cleanly (pg_data volume stays safe!)
docker compose down
```

---

### 5. Advantages & Everyday Uses
- **Advantages:** One clean file runs the entire project, new teammates get started in 1 minute (`docker compose up`), automatic linking by service name, and easy scaling (`--scale`).
- **Uses:** Local full-stack development (React + API + Postgres + Redis), automated CI tests, and single-server project demos.

---

### 6. Exam Memory Hook
- **7 Must-Write Keys:** `services`, `build`/`image`, `ports`, `environment`, `depends_on`, `volumes`, `networks`.
- **Easy Linking:** Containers connect using the **service name** (`DB_HOST=db`) automatically!
- **Main Commands:** `docker compose up -d --build`, `ps`, `logs`, `exec`, `down`.""",
        "examTip": "Include a complete multi-container `docker-compose.yml` using **all 7 keys** (`build`, `image`, `ports`, `environment`, `depends_on`, named `volumes`, `networks`) plus lifecycle commands.",
    },
    {
        "id": "devops-23",
        "unitNumber": 15,
        "topics": ["Capstone Pipeline Security Plan", "End-to-End Integration"],
        "coreRelevance": 9,
        "primaryQuestion": "Design a plan for integrating DevOps security measures into a capstone project pipeline, including authentication, access control, and vulnerability scanning tools.",
        "sources": [("Summer 2026", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Adding **DevOps security (DevSecOps)** into a **capstone CI/CD pipeline** means making sure logins are protected, permissions are tight, code and libraries have zero known security holes, and containers are scanned and signed automatically at every step—keeping deployments both **fast and safe**.

---

### 2. Detailed 4-Step Security Plan for a Capstone Project

#### Step 1: Safe Logins & Access Control (`Auth & RBAC`)
1. **Turn On 2FA Logins & Temporary Tokens (`OIDC`):** Require 2FA (MFA) for every teammate on GitHub, Docker Hub, and cloud accounts. Use short-lived **OIDC tokens** instead of saving permanent cloud passwords in GitHub.
2. **Lock `main` Branch & Limit Roles (`RBAC`):** Lock `main` so nobody pushes straight to live code—require at least 1 peer review + passing security scans. Use **Kubernetes RBAC** so CI bots only touch their own namespace.

#### Step 2: Block Leaked Passwords & Code Flaws (`Secrets, SAST & SCA`)
3. **Stop Accidental Password Commits (`Gitleaks`):** Run **Gitleaks** automatically on every push to catch and block `.env` passwords or API keys before they ever hit Git history.
4. **Scan Own Code (`SAST`) & Libraries (`SCA`):** Use **SonarQube / Semgrep** to catch SQL injection or XSS bugs in your code, and **Snyk / Dependabot** to warn about outdated vulnerable `npm` / `pip` libraries.

#### Step 3: Safe Containers, Vulnerability Gate & Signing
5. **Hardened Tiny Docker Images:** Build multi-stage images based on `alpine` or `distroless`, and switch to a non-root `USER appuser`.
6. **Automatic CVE Blocker (`Trivy`) & Digital Signature (`Cosign`):** Fail the build automatically if **Trivy** or **Docker Scout** finds any `CRITICAL` security bug, then sign safe images with **Sigstore Cosign** before pushing to the registry.

#### Step 4: Safe Live Secrets, Policy Checks & Monitoring
7. **Protected Runtime Secrets & Alarms:** Load production database passwords safely via **HashiCorp Vault** or **Kubernetes Secrets**, enforce **OPA / Kyverno** safety rules (e.g., block `root` containers), isolate DB Pods with **NetworkPolicies**, and watch alerts in **Prometheus + ELK**.

---

### 3. Visual End-to-End Security Blueprint & Tools Table

```text
[1. Safe Logins & Git] ---> [2. Code & Secret Scans] ---> [3. Image Scan & Sign] ---> [4. Live Secrets & Watch]
• 2FA + Locked main         • Gitleaks (Keys)             • Non-root Alpine          • Vault / K8s Secrets
• OIDC + K8s RBAC           • SonarQube (Code Bugs)       • Trivy (Blocks CVEs)      • OPA + NetworkPolicies
                            • Snyk / Dependabot (Libs)    • Cosign (Signed Image)    • Prometheus + ELK Alerts
```

| Security Layer | Simple Rule | Exact Tool Named |
|---|---|---|
| **Login Protection** | Mandatory 2FA + temporary OIDC keys | GitHub MFA, OIDC Tokens, SSH Keys |
| **Access Limits** | Lock `main` + minimum Kubernetes permissions | Branch Protection, **Kubernetes RBAC** |
| **Leaked Keys** | Catch committed keys & inject secrets safely | **Gitleaks**, **HashiCorp Vault** |
| **Code & Packages** | Scan app code (`SAST`) + imported libs (`SCA`) | **SonarQube**, **Snyk**, **Dependabot** |
| **Containers & Rules** | Block bad CVEs, sign images & auto-check rules | **Trivy**, **Sigstore Cosign**, **OPA / Kyverno** |

---

### 4. Practical Capstone Pipeline (`GitHub Actions` Snippet)
```yaml
name: Secure Capstone CI-CD
on: [pull_request, push]

jobs:
  security-and-build:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write       # Short-lived OIDC login (no static passwords!)
    steps:
      - uses: actions/checkout@v4
      - name: Check for Leaked Secrets
        uses: gitleaks/gitleaks-action@v2
      - name: Scan Code & Libraries
        run: npx snyk test --severity-threshold=high
      - name: Build Non-Root Image
        run: docker build -t ghcr.io/capstone/api:${{ github.sha }} .
      - name: Fail Build on Critical CVEs
        run: trivy image --exit-code 1 --severity CRITICAL ghcr.io/capstone/api:${{ github.sha }}
```

---

### 5. Benefits & Practical Tip
- **Benefits:** Prevents accidental password leaks, stops hacked libraries from reaching production, meets industry audit rules automatically, and builds real-world DevSecOps habits.
- **Practical Tip:** Fail builds strictly on `CRITICAL`/`HIGH` bugs at first so minor low-risk warnings don't frustrate the team.

---

### 6. Exam Memory Hook
- **4-Stage Order:** **1. Auth & RBAC -> 2. Secrets & Code Scan -> 3. Container Scan & Sign -> 4. Live Secrets & Monitoring**.
- **Easy Tool Pairs:** **Auth** (`2FA + K8s RBAC`), **Secrets** (`Gitleaks + Vault`), **Code/Libs** (`SonarQube + Snyk`), **Containers** (`Trivy + Cosign`), **Live Checks** (`OPA + Prometheus/ELK`).""",
        "examTip": "Present a clean **4-step blueprint** clearly naming tools for **Auth/RBAC**, **Secret/Code Scanning**, **Container Scanning/Signing**, and **Live Monitoring**.",
    },
]
