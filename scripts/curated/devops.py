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
**Containerization** is a lightweight OS-level virtualization technology that packages an application together with all its dependencies (libraries, binaries, runtime, and configuration files) into a standardized, isolated execution unit called a **container**. Unlike traditional Virtual Machines (VMs), containers share the **host operating system's kernel** while remaining isolated in user space, enabling near-native performance and high server density.

### 2. Detailed Explanation
Understanding how Docker containers differ from hypervisor-based Virtual Machines comes down to kernel sharing and hardware abstraction:

1. **Hypervisor Hardware Virtualization (VMs):**
   - Traditional virtualization uses a **Hypervisor** (Type-1 like VMware ESXi/KVM or Type-2 like VirtualBox) to emulate virtual hardware (CPU, RAM, disk, NIC).
   - Every VM must install and boot its own complete **Guest OS** (Windows/Linux), consuming gigabytes of disk and RAM before the app even launches.
2. **OS-Level Process Isolation (Docker Containers):**
   - Containers eliminate the Guest OS layer entirely. The Docker Engine (`containerd` / `runc`) runs containers directly on the **Host OS kernel**, using Linux **namespaces** (for PID, network, mount, and user isolation) and **cgroups** (for CPU/memory/I/O quotas).
3. **Startup Performance:**
   - Because VMs run full BIOS/kernel/OS boot sequences, startup takes **minutes**; containers merely start an isolated process and boot in **milliseconds to seconds**.
4. **Memory & CPU Resource Utilization:**
   - VMs pre-reserve static chunks of RAM and duplicate OS kernel memory across every VM. Containers allocate memory dynamically and share common read-only image layers via OverlayFS, cutting memory overhead by 70–90%.
5. **Disk Footprint & Server Density:**
   - A VM image typically takes 5–30 GB; a container image takes 15–200 MB. Consequently, a physical server that hosts 10 VMs can comfortably pack 100+ containers.
6. **Portability Across DevOps Pipelines:**
   - Immutable Docker images guarantee identical runtime behavior from a developer's laptop to CI runners and cloud Kubernetes nodes.

### 3. Visual Architecture & Detailed Comparison Table

```text
   VIRTUAL MACHINES (Hypervisor)             DOCKER CONTAINERS (Container Engine)
+------------------------------------+     +------------------------------------+
|   App A    |   App B    |   App C  |     |   App A    |   App B    |   App C  |
|  Bins/Libs |  Bins/Libs | Bins/Libs|     |  Bins/Libs |  Bins/Libs | Bins/Libs|
|  Guest OS  |  Guest OS  | Guest OS |     +------------------------------------+
+------------------------------------+     |   Docker Engine / containerd       |
|   Hypervisor (VMware / KVM / HV)   |     +------------------------------------+
+------------------------------------+     |           Host OS Kernel           |
|         Host OS / Hardware         |     +------------------------------------+
+------------------------------------+     |              Hardware              |
```

| Evaluation Dimension | Docker Containers | Traditional Virtual Machines (VMs) |
|---|---|---|
| **Abstraction Layer** | OS-level virtualization (shared kernel) | Hardware-level virtualization (Hypervisor) |
| **Operating System** | Shares **Host OS Kernel** | Separate full **Guest OS** per VM |
| **Startup / Boot Time** | Milliseconds to ~1–2 seconds | 30 seconds to several minutes |
| **Image Size** | Lightweight (15 MB – 200 MB) | Heavy (several GBs per VM disk) |
| **Memory & CPU Utilization** | Low overhead; dynamic resource sharing | High overhead; dedicated RAM reserved per OS |
| **Performance** | Near-native execution speed | Lower due to hypervisor & guest OS overhead |
| **Server Density** | High (50–100+ containers per host) | Moderate (5–15 VMs per host) |
| **Isolation Level** | Process-level (namespaces + cgroups) | Strong hardware-level kernel isolation |
| **Examples** | Docker, Podman, containerd, Kubernetes | VMware ESXi, Hyper-V, VirtualBox, KVM |

### 4. Practical Working Scenario
Suppose an engineering team runs a **Microservices E-Commerce Platform** (Auth API, Order API, Payment API, Search UI, Redis, PostgreSQL):
- **Using VMs:** Spinning up 6 separate Linux VMs (2 GB RAM each = 12 GB just for idle OS overhead) takes several minutes on developer laptops and creates slow CI build agents.
- **Using Docker Containers:** All 6 services boot in **under 3 seconds** using `< 1.5 GB` total RAM, sharing one Linux kernel while keeping dependencies completely isolated.

### 5. Advantages & When VMs Are Still Preferred
- **Container Advantages:** Rapid CI/CD builds, instant autoscaling, minimal cloud compute waste, and "build once, run everywhere" portability.
- **VM Advantages (Trade-off):** Superior kernel-level multi-tenant isolation and the ability to run mixed OS kernels (e.g., Windows Server + Linux) simultaneously on one bare-metal server. (In cloud production, Docker containers commonly run *inside* cloud VMs for the best of both worlds!)

### 6. Exam Memory Hook
- **VM = Hardware virtualization (Hypervisor + Guest OS)**; **Container = OS virtualization (Docker + Shared Host Kernel)**.
- **3 Big Performance Wins:** *Seconds boot time, MBs disk footprint, Near-native CPU/RAM density*.
- Remember **namespaces** (isolation) + **cgroups** (resource limits).""",
        "examTip": "Draw the side-by-side layered stack diagram and contrast **Shared Kernel, Boot Time, Image Size, Memory Density, and Isolation** in a comparison table.",
    },
    {
        "id": "devops-02",
        "unitNumber": 3,
        "topics": ["GitHub Actions Workflows", "Triggers, Jobs & Steps"],
        "coreRelevance": 12,
        "primaryQuestion": "Explain GitHub Actions, its workflow stages, triggers, and how it facilitates automation in software development.",
        "sources": [("Winter 2025", "Q.2 (b)"), ("Summer 2026", "Q.2 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**GitHub Actions** is an event-driven CI/CD and workflow automation platform natively integrated into GitHub repositories. Defined via declarative YAML files inside `.github/workflows/`, it enables development teams to automatically build, test, lint, security-scan, containerize, and deploy applications whenever repository events occur—without maintaining external CI servers.

### 2. Detailed Explanation

#### A. Core Components & Stages of a GitHub Actions Workflow
1. **Events / Triggers (`on:`):** Rules that automatically initiate a workflow run—such as `push`, `pull_request`, `schedule` (cron jobs), `release`, or manual `workflow_dispatch`.
2. **Workflows (`.github/workflows/*.yml`):** Automated pipelines triggered by events, orchestrating one or more jobs.
3. **Jobs (`jobs:`):** Distinct execution stages (e.g., `lint`, `test`, `build-docker`, `deploy`) running inside isolated runner VMs (`runs-on: ubuntu-latest`). Jobs execute in **parallel** by default unless ordered sequentially with `needs:`.
4. **Steps & Actions (`steps:`):** Ordered individual tasks inside a job. Each step either invokes a reusable community Action (`uses: actions/checkout@v4`) or executes shell commands (`run: pytest`).
5. **Runners:** Ephemeral cloud-hosted VMs (Ubuntu, Windows, macOS) or self-hosted servers that execute job steps cleanly from scratch.
6. **Secrets & Artifacts:** Encrypted repository secrets (`${{ secrets.DOCKER_TOKEN }}`) protect credentials, while `actions/upload-artifact` passes build binaries or test reports between stages.

#### B. How GitHub Actions Facilitates Automation
7. **Automated PR Quality Gates:** Runs unit tests, linters, and coverage checks on every Pull Request before reviewers even inspect code.
8. **Cross-Platform Test Matrices (`strategy.matrix`):** Automatically tests an app across multiple Node/Python versions and OSes in parallel.
9. **Automated Releases & Deployments:** Builds Docker images, pushes to Docker Hub/GHCR, and deploys to Kubernetes or GitHub Pages on merge to `main`.

### 3. Visual Workflow Architecture & Trigger Reference

```text
[GitHub Event: push / pull_request / cron]
                |
                v
+-------------------------------------------------------------------+
|               Workflow (.github/workflows/ci-cd.yml)              |
|  +-------------------------+       +---------------------------+  |
|  | Job 1: test             |       | Job 2: build-and-deploy   |  |
|  | (ubuntu-latest runner)  | ----> | (needs: test)             |  |
|  | 1. actions/checkout@v4  |       | 1. Build Docker Image     |  |
|  | 2. Setup Python / Node  |       | 2. Trivy CVE Scan         |  |
|  | 3. Run Unit Tests       |       | 3. Push & Deploy to Cloud |  |
|  +-------------------------+       +---------------------------+  |
+-------------------------------------------------------------------+
```

| Trigger (`on:`) | When It Fires | Common Automation Use Case |
|---|---|---|
| **`push`** | Code pushed to specified branches (`main`) | Run CI builds & deploy to staging/prod |
| **`pull_request`** | PR opened or updated | Automated code lint + unit test validation |
| **`schedule`** | Cron interval (`0 2 * * *`) | Nightly security scans & integration tests |
| **`workflow_dispatch`** | Manual button click in GitHub UI | On-demand production release / rollback |

### 4. Practical Working Workflow Example (`.github/workflows/ci-cd.yml`)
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

### 5. Advantages & Limitations
- **Advantages:** Zero server maintenance (SaaS runners), tight native integration with GitHub PRs/Issues/Secrets, massive reusable Marketplace ecosystem, and clean YAML pipelines-as-code.
- **Limitations:** Vendor lock-in to GitHub, usage minute limits on free private repos, and debugging complex workflows requires inspecting remote logs (or tools like `act`).

### 6. Exam Memory Hook
- **Hierarchy:** **Event (`on`) → Workflow (`.github/workflows/*.yml`) → Jobs (`runs-on`, `needs`) → Steps (`uses` / `run`)**.
- **4 Key Triggers:** `push`, `pull_request`, `schedule` (cron), `workflow_dispatch`.
- **Execution Rule:** Jobs run in **parallel** by default unless chained with **`needs:`**.""",
        "examTip": "Show the **Event → Workflow → Jobs (`needs:`) → Steps (`uses`/`run`)** architecture and write a complete `.github/workflows/ci-cd.yml` snippet with `secrets`.",
    },
    {
        "id": "devops-03",
        "unitNumber": 7,
        "topics": ["Continuous Delivery vs Continuous Deployment"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain and differentiate between Continuous Delivery and Continuous Deployment in DevOps.",
        "sources": [("Winter 2025", "Q.3 OR (b)"), ("Summer 2026", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Continuous Delivery** and **Continuous Deployment** are consecutive maturity stages in a DevOps release pipeline following Continuous Integration (CI). **Continuous Delivery** ensures every passing code change is automatically built, tested, and staged so it is always ready to ship—requiring a **manual human approval** before deploying to production. **Continuous Deployment** eliminates that manual gate by **automatically releasing every pipeline-validated build directly to production**.

### 2. Detailed Explanation
1. **Shared Foundation (Automated CI + Packaging):**
   - Both practices start identically: developers commit code to Git, triggering automated builds, unit tests, static analysis, and artifact/container creation.
2. **How Continuous Delivery Works:**
   - Once CI passes, the pipeline automatically deploys the artifact to a **Staging / UAT environment** and runs integration, load, and security tests.
   - The pipeline then **pauses at a release gate**, waiting for a Release Manager, QA Lead, or Product Owner to click *"Approve Deploy"* based on business timing or compliance windows.
3. **How Continuous Deployment Works:**
   - Removes all human sign-off gates after code review/merge. If automated unit, integration, contract, and canary checks pass, the new version rolls out directly to live users multiple times per day.
4. **Testing & Observability Prerequisites:**
   - Continuous Deployment demands mature **test automation** (high coverage, reliable E2E tests), **progressive delivery** (canary / blue-green rollouts, feature flags), and **automated monitoring rollbacks** so bad releases auto-revert in seconds.
5. **Choosing Between Them:**
   - Regulated industries (banking, healthcare, avionics) or marketing-timed releases prefer **Continuous Delivery**; high-velocity SaaS/web companies (Netflix, Amazon, Meta) thrive with **Continuous Deployment**.

### 3. Visual Pipeline Comparison & Difference Table

```text
Continuous Integration:  [Code] -> [Build] -> [Unit Tests]
                                                   |
Continuous Delivery:     [Code] -> [Build] -> [Unit/Int Tests] -> [Staging] --(MANUAL APPROVAL)--> [Production]
                                                                                  ^
Continuous Deployment:   [Code] -> [Build] -> [Unit/Int Tests] -> [Staging] -----(AUTOMATIC)-----> [Production]
```

| Dimension | Continuous Delivery | Continuous Deployment |
|---|---|---|
| **Production Release Trigger** | **Manual human approval** (button click / sign-off) | **Fully automated** upon passing all pipeline checks |
| **Human Intervention** | Required before final production go-live | None after Pull Request merge |
| **Deployment Frequency** | Scheduled / business-driven (daily, weekly) | Continuous (dozens/hundreds of times daily) |
| **Test Suite Dependency** | Strong automated unit & integration tests | **Extremely robust** automated E2E + smoke + canary tests |
| **Rollback & Monitoring** | Scheduled maintenance / manual or scripted rollback | Mandatory **automated health checks & auto-rollback** |
| **Risk & Compliance Control** | Easier regulatory audit sign-off & release scheduling | Fastest user feedback; relies on feature flags for release timing |
| **Best Fit** | FinTech, Enterprise ERP, Healthcare, Hardware-linked apps | SaaS web platforms, E-commerce, Cloud APIs |

### 4. Concrete Pipeline Walkthrough Example (E-Commerce Checkout Service)
1. **Continuous Delivery Flow:** A developer fixes a tax-calculation bug and merges to `main`. Jenkins builds Docker image `checkout:v2.1`, deploys it automatically to `staging`, runs automated Selenium/API suites, and sends a Slack prompt: *"v2.1 ready—Approve Production?"* The tech lead approves after Friday's peak sale ends.
2. **Continuous Deployment Flow:** The exact same merge passes all CI/staging tests and immediately shifts **5% canary traffic** on Kubernetes to `checkout:v2.1`. Prometheus verifies 0% error spike for 5 minutes and automatically promotes to **100% production** without human clicks.

### 5. Advantages & Challenges
- **Advantages of Both:** Eliminates stressful "big bang" release nights, reduces deployment errors via automation, and keeps software perpetually shippable.
- **Challenges:** Writing flaky or slow E2E tests stalls Continuous Deployment; cultural fear of releasing automatically without feature flags and real-time observability.

### 6. Exam Memory Hook
- **Continuous Delivery = Automated up to Staging + Manual Approval to Prod** (*"Always ready to deploy"*).
- **Continuous Deployment = Automated ALL the way to Prod** (*"Zero human intervention"*).
- Draw the 2-line pipeline diagram highlighting the **Manual Gate vs Automatic** arrow between Staging and Production!""",
        "examTip": "Draw the two stacked pipeline diagrams highlighting **Manual Approval vs Automatic Release** between Staging and Production, and include a 7-row comparison table.",
    },
    {
        "id": "devops-04",
        "unitNumber": 8,
        "topics": ["Configuration Management", "Ansible Architecture & Playbooks"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Configuration Management? Explain Ansible architecture, its working, and its role in DevOps.",
        "sources": [("Winter 2025", "Q.3 OR (a)"), ("Summer 2026", "Q.3 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Configuration Management (CM)** is the automated engineering practice of establishing, tracking, and maintaining servers, software packages, OS configurations, and application files in a **consistent, desired, and version-controlled state** across all environments. **Ansible** is an open-source, **agentless** configuration management and IT automation engine that uses human-readable YAML **Playbooks** over standard SSH/WinRM to provision and configure infrastructure reliably.

### 2. Detailed Explanation

#### A. Why Configuration Management Matters in DevOps
1. **Eliminates Configuration Drift:** Manual SSH edits cause "snowflake servers" where QA and Production behave differently. CM enforces identical configuration from Git across 1 or 1,000 servers.
2. **Idempotency & Repeatability:** Running an Ansible playbook once or ten times safely converges the system to the exact desired state without duplicating lines or breaking running services.

#### B. Key Components of Ansible Architecture
3. **Control Node:** Any Linux/macOS machine (or WSL) with Python and Ansible installed where `ansible` / `ansible-playbook` commands are executed.
4. **Managed Nodes (Target Hosts):** Remote servers (bare-metal, VMs, cloud instances) controlled by Ansible. Because Ansible is **agentless**, no special background daemon needs to be installed on Managed Nodes—only SSH + Python.
5. **Inventory (`hosts.ini` / `inventory.yml`):** Lists target host IP addresses/hostnames organized into logical groups (`[webservers]`, `[dbservers]`) along with group variables.
6. **Playbooks (`*.yml`):** Declarative YAML files containing one or more **Plays**, mapping target host groups to ordered **Tasks** and optional **Handlers** (triggered on change, e.g., restarting Nginx).
7. **Modules & Plugins:** Modules (`apt`, `yum`, `copy`, `template`, `service`, `user`, `docker_container`) are tiny Python units pushed temporarily over SSH to execute tasks idempotently on Managed Nodes, then removed after execution.

### 3. Visual Architecture & Push-Based Working Flow

```text
+-------------------------------------------------------+
|                ANSIBLE CONTROL NODE                   |
|  +---------------+  +------------+  +--------------+  |
|  | Playbooks.yml |  | Inventory  |  |   Modules    |  |
|  | (Desired YAML)|  | (hosts.ini)|  | (apt/service)|  |
|  +-------+-------+  +-----+------+  +------+-------+  |
+----------|----------------|----------------|----------+
           |    Pushes Python Modules over SSH / WinRM (Agentless)
     +-----+----------------+----------------+
     v                                       v
+-----------------------+       +-----------------------+
|   Managed Node 1      |       |   Managed Node 2      |
|   (web1.example.com)  |       |   (db1.example.com)   |
|   Python + SSH        |       |   Python + SSH        |
+-----------------------+       +-----------------------+
```

| CM Aspect | Traditional Manual / Agent CM (Chef/Puppet) | Ansible (Push & Agentless) |
|---|---|---|
| **Architecture** | Requires Master + Agent daemon on every node | **Agentless** (uses built-in SSH / WinRM) |
| **Execution Model** | Pull-based polling | **Push-based** from Control Node |
| **Language** | Custom Ruby DSL | Clean **YAML** Playbooks |
| **Setup Effort** | Complex certificate & agent installation | Zero agent setup; runs immediately over SSH |

### 4. Practical Working Example (`inventory.ini` + `deploy_nginx.yml`)
1. **Define Inventory (`hosts.ini`):**
   ```ini
   [webservers]
   192.168.1.10 ansible_user=ubuntu
   192.168.1.11 ansible_user=ubuntu
   ```
2. **Write Playbook (`deploy_nginx.yml`):**
   ```yaml
   - name: Configure and Start NGINX Web Servers
     hosts: webservers
     become: true
     tasks:
       - name: Ensure nginx package is installed
         ansible.builtin.apt:
           name: nginx
           state: present
           update_cache: true

       - name: Copy custom index.html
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
3. **Execute:** Run `ansible-playbook -i hosts.ini deploy_nginx.yml`. Ansible connects over SSH, installs `nginx` only if absent, updates `index.html` only if changed, and fires the handler to restart NGINX cleanly.

### 5. Advantages, Disadvantages & Role in DevOps
- **Advantages:** Agentless simplicity, fast onboarding via YAML, idempotent execution, vast Ansible Galaxy role ecosystem, and seamless integration into Jenkins/GitHub Actions CD pipelines.
- **Disadvantages:** Slower than compiled agent tools when managing tens of thousands of nodes simultaneously; weaker stateful drift-tracking than Terraform for cloud infra provisioning.

### 6. Exam Memory Hook
- **Configuration Management** eliminates **configuration drift** via versioned automation.
- **3 Golden Keywords for Ansible:** **Agentless (SSH/WinRM)**, **Push-based**, **Idempotent YAML Playbooks**.
- **5 Architecture Pieces:** *Control Node, Managed Nodes, Inventory, Playbooks, Modules (+ Handlers)*.
- Role in DevOps: Automates server provisioning, OS patching, middleware setup, and multi-node deployments.""",
        "examTip": "Draw the **Control Node (Playbook + Inventory + Modules) —[SSH]→ Managed Nodes** diagram, emphasize **Agentless & Idempotent**, and write a short working YAML playbook.",
    },
    {
        "id": "devops-05",
        "unitNumber": 9,
        "topics": ["Images, Containers & Registries"],
        "coreRelevance": 12,
        "primaryQuestion": "Explain Docker images, containers, and registries. Show how to create and run a Docker container from a pre-built image with commands.",
        "sources": [("Winter 2025", "Q.2 OR (b)"), ("Summer 2026", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker** packages software into portable units using three interconnected building blocks: a **Docker Image** (immutable read-only software blueprint), a **Docker Container** (live isolated runtime instance of an image), and a **Docker Registry** (centralized repository for storing and sharing images). Mastering how images are pulled from registries and executed as containers is fundamental to DevOps workflows.

### 2. Detailed Explanation

1. **Docker Image (Read-Only Layered Template):**
   - Contains the complete filesystem snapshot required to execute an application: base OS libraries (`alpine`/`ubuntu`), language runtime, application code, environment defaults, and startup metadata (`CMD`/`ENTRYPOINT`).
   - Images are stacked in **immutable UnionFS layers**, meaning multiple containers share common layers on disk without duplicating storage.
2. **Docker Container (Runnable Writable Instance):**
   - A live, isolated process launched from a Docker image. Docker attaches a thin **read–write top layer** over the image's read-only layers and isolates it via Linux **namespaces** and **cgroups**.
   - Containers are **ephemeral**—multiple containers can be instantiated from one image (`web-1`, `web-2`), paused, stopped, or deleted without altering the underlying image.
3. **Docker Registry (Image Distribution Hub):**
   - Server-side storage and distribution platform hosting versioned image repositories (e.g., **Docker Hub**, GitHub Container Registry `ghcr.io`, Amazon ECR, Google Artifact Registry).
   - Supports public and private repositories via `docker push` (publish) and `docker pull` (download).
4. **Creating vs. Running from a Pre-Built Image:**
   - Users can either split setup into `docker pull` → `docker create` → `docker start`, or invoke **`docker run`**, which automates pulling (if absent), creating the container layer, wiring ports/networks, and starting the container process in a single step.

### 3. Visual Relationship Diagram & Lifecycle Commands

```text
[Docker Registry (Docker Hub)]
        |  (1. docker pull nginx:latest)
        v
[Local Docker Image (Read-Only Layers)]
        |  (2. docker create / docker run -d -p 8080:80)
        v
[Running Docker Container (+ Writable Layer, Isolated Process)]
```

| Object | Role | Key Docker CLI Commands |
|---|---|---|
| **Docker Registry** | Stores & distributes tagged images remotely | `docker login`, `docker search`, `docker push`, `docker pull` |
| **Docker Image** | Immutable, layered app blueprint | `docker images`, `docker build -t app:1.0 .`, `docker rmi` |
| **Docker Container** | Live running instance of an image | `docker create`, `docker run`, `docker start/stop`, `docker ps`, `docker exec`, `docker logs`, `docker rm` |

### 4. Step-by-Step: Creating & Running a Container from a Pre-Built Image
Suppose we want to run an **NGINX web server** (or **MongoDB**) from Docker Hub:

```bash
# Step 1: Search and download the pre-built image from Docker Hub
docker search nginx
docker pull nginx:latest
docker images                          # Confirm image appears locally

# Step 2 (Method A - Two-Step Create & Start):
docker create --name web-demo -p 8080:80 nginx:latest
docker start web-demo

# Step 2 (Method B - Recommended Single Command):
# -d: detached background mode | -p 8080:80: host:container port | --name: custom name
docker run -d --name web-server -p 8080:80 nginx:latest

# Step 3: Verify, monitor logs, and interact with the running container
docker ps                              # Lists running containers & port mappings
docker logs -f web-server              # Streams container stdout/stderr HTTP logs
docker exec -it web-server bash        # Opens interactive shell inside container

# Step 4: Stop and clean up when done
docker stop web-server                 # Sends SIGTERM to gracefully halt container
docker rm web-server                   # Removes stopped container cleanly
```
*(Opening `http://localhost:8080` serves the live containerized NGINX site immediately.)*

### 5. Advantages & DevOps Applications
- **Advantages:** Eliminates manual server package installation, saves storage via shared image layers, guarantees exact environment consistency across Dev/QA/Prod, and enables instant version rollbacks.
- **Applications:** Running standardized middleware (NGINX, Redis, PostgreSQL) in seconds, isolating microservice deployments, and executing ephemeral CI test environments.

### 6. Exam Memory Hook
- **Registry (Store)** $\xrightarrow{\text{pull}}$ **Image (Read-Only Blueprint)** $\xrightarrow{\text{create / run}}$ **Container (Writable Running Instance)**.
- **Key `docker run` Flags:** `-d` (detached), `-p host:cont` (ports), `-e KEY=VAL` (env vars), `-v vol:path` (volume), `--name` (custom name).
- Remember both the **2-step (`create` + `start`)** and **1-step (`run`)** lifecycle commands.""",
        "examTip": "Define all 3 concepts cleanly, draw the **Registry → Image → Container** flow, and list exact `pull`, `create`, `start`, `run -d -p`, `ps`, `exec`, `logs`, `stop`, and `rm` commands.",
    },
    {
        "id": "devops-06",
        "unitNumber": 11,
        "topics": ["Kubernetes Architecture & Control Plane", "Orchestration Advantages"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Kubernetes orchestration? Describe the components of Kubernetes architecture and discuss its advantages.",
        "sources": [("Winter 2025", "Q.4 (a)"), ("Summer 2026", "Q.4 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Kubernetes (K8s)** is an open-source container orchestration platform (originally developed by Google and now maintained by CNCF) that automates the **deployment, scheduling, scaling, networking, load balancing, and self-healing** of containerized applications across clusters of hosts. It replaces fragile manual container management with a declarative, resilient cluster architecture.

### 2. Detailed Explanation: Kubernetes Architecture
A Kubernetes cluster is divided into two distinct planes: the **Master Node (Control Plane)** that makes global scheduling/state decisions, and **Worker Nodes** that actually execute application Pods.

#### A. Master Node (Control Plane Components)
1. **kube-apiserver (API Server):** The central REST front-end gateway for the entire cluster. All `kubectl` commands, dashboard requests, and internal node reports pass through and are validated by the API Server.
2. **etcd:** A strongly consistent, distributed key–value database storing the complete cluster state, configuration, Secrets, and desired object definitions.
3. **kube-scheduler:** Monitors newly created Pods that lack an assigned host and selects the optimal Worker Node based on CPU/memory capacity, affinity/anti-affinity rules, and node health.
4. **kube-controller-manager:** Runs continuous background reconciliation loops (ReplicaSet Controller, Node Controller, Deployment Controller) that compare *actual cluster state* to *desired state* and recover from failures automatically.

#### B. Worker Node Components (Data Plane)
5. **kubelet:** Primary agent running on every Worker Node; reads `PodSpecs` from the API Server and guarantees those containers stay running and healthy.
6. **Container Runtime:** Low-level engine executing containers on the node (e.g., `containerd`, `CRI-O`).
7. **kube-proxy:** Maintains iptables/IPVS networking rules on each Worker Node to route Service traffic and perform internal load balancing across Pod IPs.
8. **Pods:** The smallest deployable unit on Worker Nodes, wrapping one or more containers sharing storage and a network namespace (`localhost`).

### 3. Visual Architecture Diagram & Advantages Summary

```text
+-------------------------------------------------------------------+
|                   MASTER NODE (Control Plane)                     |
|  +-----------------+   +---------+   +-----------+   +---------+  |
|  |  kube-apiserver |<->|  etcd   |   |   kube-   |   |  kube-  |  |
|  | (REST / kubectl)|   | (KV DB) |   | scheduler |   |controllr|  |
|  +--------+--------+   +---------+   +-----------+   | manager |  |
+-----------|------------------------------------------+---------+--+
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

| Advantage of Kubernetes Orchestration | How It Helps DevOps Teams |
|---|---|
| **1. Automated Scheduling & Bin-Packing** | Places containers onto nodes with optimal CPU/RAM utilization |
| **2. Self-Healing & High Availability** | Auto-restarts crashed containers and reschedules Pods off dead nodes |
| **3. Horizontal Auto-Scaling (HPA)** | Dynamically adds/removes Pod replicas as traffic spikes or drops |
| **4. Zero-Downtime Rolling Updates & Rollbacks** | Gradually shifts traffic to new versions; instantly rolls back on errors |
| **5. Service Discovery & Load Balancing** | Stable DNS/VIPs (`Service`) abstract away ephemeral Pod IPs |
| **6. Declarative Config & Multi-Cloud Portability** | Same YAML runs identically on Minikube, AWS EKS, GCP GKE, and Azure AKS |

### 4. Practical Orchestration Scenario
Consider an e-commerce app (`React UI`, `Node API`, `Redis`, `MySQL`):
1. DevOps applies YAML manifests (`kubectl apply -f app.yaml`) to the **API Server**, which persists desired state (`replicas: 3`) in **etcd**.
2. **Scheduler** spreads the 3 API Pods across Worker Node 1 and Worker Node 2; **Kubelet** + **containerd** start them; **Kube Proxy** configures load-balanced routing.
3. If Worker Node 2 loses power, **Controller Manager** immediately detects the missing Pod and instructs **Scheduler** + **Kubelet** on healthy nodes to launch a replacement—preserving 100% uptime.

### 5. Advantages vs. Challenges
- **Advantages:** High availability, fault tolerance, elastic scaling, cost optimization, and declarative GitOps compatibility.
- **Challenges:** Steep learning curve, YAML configuration overhead, and operational complexity for small single-server projects (where Docker Compose suffices).

### 6. Exam Memory Hook
- **Control Plane (4):** *API Server, etcd, Scheduler, Controller Manager*.
- **Worker Node (3 + Pods):** *Kubelet, Kube-Proxy, Container Runtime*.
- **Top 5 Advantages:** *Self-Healing, Auto-Scaling, Rolling Updates/Rollbacks, Service Load Balancing, Multi-Cloud Portability*.""",
        "examTip": "Draw the **Master Node ↔ Worker Nodes** block diagram clearly, explain all 7 components, and include a structured table of **5–6 DevOps orchestration advantages**.",
    },
    {
        "id": "devops-07",
        "unitNumber": 12,
        "topics": ["Deployment Manifests", "Scaling & Self-Healing"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain how to deploy a containerized application on Kubernetes using a Deployment manifest, and how Kubernetes manages scaling and self-healing.",
        "sources": [("Winter 2025", "Q.5 (a)"), ("Summer 2026", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
In Kubernetes, a **Deployment** is a declarative controller resource (written in YAML) used to define and manage the desired state of stateless containerized applications. Rather than creating ephemeral Pods directly, DevOps engineers submit a **Deployment manifest** (typically paired with a **Service manifest**) so Kubernetes automates Pod rollout, **horizontal scaling**, **rolling updates**, and continuous **self-healing**.

### 2. Detailed Explanation

#### A. Step-by-Step Application Deployment Process
1. **Containerize & Push Image:** Build the application Docker image (`docker build -t myorg/webapp:1.0 .`) and push it to an accessible container registry (Docker Hub/GHCR).
2. **Author the Deployment & Service YAML Manifest (`webapp.yaml`):**
   - `Deployment` specifies `replicas`, `selector.matchLabels`, Pod `template` (container image, ports, CPU/RAM requests/limits), and health probes (`livenessProbe` / `readinessProbe`).
   - `Service` exposes the Pods stably via `ClusterIP`, `NodePort`, or `LoadBalancer`.
3. **Apply Manifest to Cluster (`kubectl apply -f webapp.yaml`):**
   - `kube-apiserver` persists the spec in `etcd`; the **Deployment Controller** creates a **ReplicaSet**; `kube-scheduler` assigns Pods to Worker Nodes; `kubelet` launches containers.
4. **Verify Rollout & Connectivity:** Inspect status with `kubectl get deployments,pods,svc` and `kubectl rollout status`.

#### B. How Kubernetes Manages Scaling
5. **Manual & Declarative Scaling:** Changing `replicas: 3` to `replicas: 6` in YAML (or running `kubectl scale deployment webapp --replicas=6`) causes the ReplicaSet controller to immediately provision 3 extra Pods across available nodes.
6. **Horizontal Pod Autoscaler (HPA):** `kubectl autoscale` monitors CPU/memory metrics via `metrics-server` and automatically scales Pod counts between `--min` and `--max` bounds as traffic fluctuates.

#### C. How Kubernetes Manages Self-Healing
7. **Continuous Reconciliation Loop:** The Controller Manager constantly runs a control loop comparing **Actual State** vs. **Desired State (`replicas: 3`)**:
   - **Container Crash / Probe Failure:** If the app deadlocks or fails its `livenessProbe`, `kubelet` restarts the container in-place automatically.
   - **Pod Deletion or Node Failure:** If a Pod is deleted or a Worker Node goes offline, the ReplicaSet controller detects `actual (2) < desired (3)` and immediately schedules a fresh replacement Pod onto a healthy Worker Node.

### 3. Visual Reconciliation Diagram & Manifest Example

```text
+----------------------------------+
| Deployment (Desired Replicas: 3) |
+----------------+-----------------+
                 | manages
                 v
+----------------------------------+     [Self-Healing Loop]
|     ReplicaSet Controller        | <--- Monitors actual vs desired count
+-------+----------------+---------+      (Node fails or Pod crashes -> spawns Pod 3!)
        |                |
        v                v
    [Pod 1]          [Pod 2]       [Pod 3 (Auto-recreated!)]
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

### 4. Practical CLI Execution & Self-Healing Demo
```bash
# 1. Deploy application and Service
kubectl apply -f webapp.yaml

# 2. Verify Deployment, ReplicaSet, Pods & LoadBalancer IP
kubectl get deployments,rs,pods,svc

# 3. Scale dynamically (Manual & Autoscaling)
kubectl scale deployment webapp-deploy --replicas=5
kubectl autoscale deployment webapp-deploy --min=2 --max=10 --cpu-percent=75

# 4. Simulate failure -> Watch Kubernetes self-heal!
kubectl delete pod <pod-name>
kubectl get pods     # Immediately shows a new Pod creating to restore 5/5 replicas!

# 5. Zero-downtime update & instant rollback if needed
kubectl set image deployment/webapp-deploy webapp=myorg/webapp:2.0
kubectl rollout undo deployment/webapp-deploy
```

### 5. Advantages & Considerations
- **Advantages:** Eliminates single points of failure, handles elastic traffic surges automatically, enables zero-downtime rolling upgrades, and maintains strict declarative auditability via Git.
- **Consideration:** Stateful workloads (like MySQL/MongoDB) require **`StatefulSet`** + `PersistentVolumeClaim` rather than standard stateless `Deployment` objects.

### 6. Exam Memory Hook
- **Deploy Steps:** Build & Push Image → Write `Deployment` + `Service` YAML → `kubectl apply -f` → Verify via `kubectl get pods,svc`.
- **Scaling:** Manual (`kubectl scale`) or Automatic (**HPA** via CPU/RAM thresholds).
- **Self-Healing:** **`kubelet` + `livenessProbe`** restarts broken containers; **ReplicaSet Controller** replaces deleted/node-failed Pods to match `spec.replicas`.""",
        "examTip": "Include a complete YAML with `Deployment` (`replicas`, `livenessProbe`, `readinessProbe`) + `Service`, `kubectl apply/scale/rollout` commands, and explain the **desired vs actual state loop**.",
    },
    {
        "id": "devops-08",
        "unitNumber": 13,
        "topics": ["Monitoring & Feedback Importance"],
        "coreRelevance": 13,
        "primaryQuestion": "Discuss the importance of Monitoring, Logging, and Continuous Feedback in a DevOps environment.",
        "sources": [("Winter 2025", "Q.5 (b)"), ("Summer 2026", "Q.5 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Continuous Monitoring, Logging, and Feedback** form the right-hand operational loop of the DevOps infinity lifecycle. **Monitoring** collects real-time quantitative system metrics (CPU, memory, latency, error rates), **Logging** records detailed timestamped event traces across services, and **Continuous Feedback** converts that production telemetry into proactive alerts, automated rollbacks, and developer backlog improvements.

### 2. Detailed Explanation: Why They Are Critical in DevOps

1. **Rapid Incident Detection & Lower MTTR (Mean Time to Recovery):**
   - High-frequency CI/CD releases increase the pace of change. Automated alerting rules (Prometheus Alertmanager, PagerDuty) detect memory leaks, latency spikes, or HTTP 5xx surges within seconds—long before customers flood support desks.
2. **Root Cause Analysis (RCA) Across Distributed Microservices:**
   - In containerized environments where ephemeral Pods vanish after crashing, centralized logging (**ELK Stack**, **Grafana Loki**) preserves full stack traces, request IDs, and system events for fast post-incident debugging.
3. **Validating Automated Deployments (Canary & Rollbacks):**
   - Monitoring golden signals (**Latency, Traffic, Errors, Saturation**) right after a CI/CD release verifies deployment health and can trigger automatic rollbacks if error budgets degrade.
4. **Proactive Capacity Planning & Cloud Cost Optimization:**
   - Historical Grafana dashboards reveal underutilized VMs/containers (saving cloud bills) as well as creeping disk or traffic trends requiring proactive scaling.
5. **Security Monitoring & Regulatory Audit Compliance:**
   - Immutable audit logs detect brute-force login attempts, unauthorized Kubernetes API calls, or anomalous container outbound traffic (e.g., via Falco + SIEM).
6. **Closing the DevOps Continuous Feedback Loop:**
   - Production telemetry and real-user performance data feed directly back to developers and product managers in **Plan**, driving data-informed bug fixes and UX improvements.

### 3. Observability Pillars & Tooling Matrix

```text
[Production Apps / Containers / K8s]
   |--- Metrics (CPU, Latency, 5xx) ---> [Prometheus] ------> [Grafana Dashboards & Alerts]
   |--- Logs (stdout, app errors) -----> [Logstash/Fluentd]-> [Elasticsearch + Kibana (ELK)]
   |--- Feedback & Actions ------------> [Auto-Rollback / Slack Alerts / Next Sprint Plan]
```

| Telemetry Pillar | What It Answers | Standard DevOps Tools |
|---|---|---|
| **Metrics (Monitoring)** | *"Is the system healthy right now? How fast/loaded?"* | **Prometheus, Grafana, Datadog, CloudWatch** |
| **Logs (Centralized Logging)** | *"What exact error occurred and why at 14:03:22?"* | **ELK Stack (Elasticsearch, Logstash, Kibana), Loki** |
| **Distributed Tracing** | *"Which microservice caused this slow request?"* | **Jaeger, OpenTelemetry, Zipkin** |
| **Alerting & Feedback** | *"Who needs to respond or auto-remediate?"* | **Alertmanager, PagerDuty, Slack Webhooks** |

### 4. Practical Working Example (Automated Release Feedback Loop)
1. A DevOps team deploys `payment-service:v3.2` via Jenkins to Kubernetes.
2. **Prometheus** scrapes `/metrics` every 15 seconds and detects `http_requests_total{status="500"}` jumping from `0.1%` to `6.5%`.
3. **Alertmanager** fires a critical Slack/PagerDuty alert and triggers an automated rollback to `v3.1`.
4. Developers open **Kibana** (`service:payment-service AND level:ERROR`) to read the persisted container log stack trace (`NullPointerException` on currency header), fix it, add a regression unit test, and ship `v3.3` safely.

### 5. Advantages & Challenges
- **Advantages:** Maximizes uptime/SLAs, shrinks MTTR from hours to minutes, fosters data-driven engineering decisions, and builds confidence in Continuous Deployment.
- **Challenges:** Alert fatigue from noisy thresholds, high log storage costs if verbose debug logs aren't filtered/rotated, and instrumentation effort across polyglot services.

### 6. Exam Memory Hook
- **3 Pillars of Observability:** **Metrics** (Prometheus/Grafana), **Logs** (ELK/Loki), **Traces** (OpenTelemetry/Jaeger).
- **6 Core Benefits:** *Lower MTTR, Fast Root Cause Analysis, Automated Deployment Validation/Rollback, Capacity/Cost Planning, Security Auditing, Continuous Feedback to Plan*.
- Connect directly to the **Four Golden Signals**: *Latency, Traffic, Errors, Saturation*.""",
        "examTip": "Cover **all 3 observability pillars (Metrics, Logs, Traces)**, name **Prometheus + Grafana + ELK Stack**, and emphasize **MTTR reduction + Automated Feedback Loop**.",
    },
    {
        "id": "devops-09",
        "unitNumber": 4,
        "topics": ["CI Concepts & Importance", "CI/CD Pipeline Efficiency"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Continuous Integration (CI)? Explain its importance and how CI/CD pipelines improve software development efficiency.",
        "sources": [("Winter 2025", "Q.1 (a)"), ("Summer 2026", "Q.5 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Continuous Integration (CI)** is a foundational DevOps software development practice in which developers integrate code changes into a shared central repository frequently (multiple times per day). Every commit or Pull Request automatically triggers a pipeline that compiles the code, runs automated tests, and performs quality/security checks—detecting integration bugs within minutes. Paired with **Continuous Delivery/Deployment (CD)**, CI/CD pipelines dramatically accelerate delivery speed and software reliability.

### 2. Detailed Explanation: Importance of CI & Efficiency Gains of CI/CD

1. **Eliminates "Integration Hell":**
   - In traditional workflows, developers worked in isolated branches for weeks and merged right before release—causing massive, painful merge conflicts. Frequent small commits keep branches closely synchronized.
2. **Immediate Bug Detection & Cheaper Fixes:**
   - When a build breaks 3 minutes after a developer pushes a 30-line commit, the author remembers the exact context and fixes it immediately—catching defects 10x cheaper than in late QA cycles.
3. **Automated, Repeatable Quality Gates:**
   - Every commit runs standardized unit tests, linters, code coverage checks, and SAST scans (`SonarQube`) automatically, removing manual QA verification bottlenecks.
4. **Faster Release Velocity & Time-to-Market:**
   - Automating build, test, packaging, and deployment steps compresses release cycles from months or weeks down to hours or minutes.
5. **Higher Developer Productivity & Focus:**
   - Engineers stop wasting hours manually building JARs/Docker images, FTPing files, or writing deployment checklists and focus directly on product features.
6. **Reliable, Predictable Deployments:**
   - Standardized pipeline-as-code (`Jenkinsfile`, `.github/workflows/*.yml`) builds immutable artifacts tested identically across dev, staging, and production—drastically lowering Change Failure Rate.

### 3. Visual CI/CD Pipeline Flow & Before/After Table

```text
[Developer Commit] -> [SCM Webhook] -> [CI Build & Compile] -> [Automated Tests & SAST]
                                                                          |
     [Production Monitor] <-- [CD Deploy Staging/Prod] <-- [Package Docker Image / Artifact]
```

| Metric / Workflow Aspect | Traditional Manual Releases | Automated CI/CD Pipeline |
|---|---|---|
| **Merge Frequency** | Monthly / end of sprint ("Integration Hell") | Multiple times daily (small safe commits) |
| **Bug Discovery Time** | Days or weeks later in manual QA | Within **2–5 minutes** of push |
| **Build & Packaging** | Manual developer steps ("works on my laptop") | Reproducible automated artifact/container builds |
| **Deployment Speed** | Hours of manual downtime & checklists | Minutes via automated zero-downtime rollout |
| **Developer Overhead** | High operational toil | Minimal toil; automated PR feedback |

### 4. Practical Working CI/CD Scenario
Suppose a 6-developer team builds a REST API:
1. Developer pushes a branch and opens a Pull Request on GitHub.
2. **CI Stage (Jenkins / GitHub Actions)** checks out the code, compiles dependencies, runs 250 unit tests (`pytest`/`JUnit`), checks style/coverage (`SonarQube`), and blocks merging if any test fails.
3. Once merged to `main`, **CD Stage** builds a versioned Docker image, scans it with `Trivy`, pushes it to a registry, and rolls it out to staging/production Kubernetes automatically.

### 5. Advantages & Implementation Prerequisites
- **Advantages:** Higher code quality, rapid customer feedback, smaller blast radius per change, and measurable DORA improvements (higher deployment frequency, shorter lead time, lower failure rate).
- **Prerequisites for Success:** Disciplined version control, fast reliable automated tests, trunk-based or short-lived branching, and team commitment to *"never leave `main` broken"*.

### 6. Exam Memory Hook
- **CI = Frequent commits + Automated Build + Automated Tests on every push**.
- **6 Efficiency Wins:** *No Integration Hell, Fast Bug Feedback, Automated Quality Gates, Rapid Time-to-Market, Zero Manual Build Toil, Consistent Deployments*.
- Anchor answers to **DORA Metrics**: *Deployment Frequency ↑, Lead Time ↓, Change Failure Rate ↓, MTTR ↓*.""",
        "examTip": "Contrast **traditional 'integration hell'** against **CI/CD automated quality gates**, draw the 6-stage pipeline flow, and highlight **DORA metrics**.",
    },
    {
        "id": "devops-10",
        "unitNumber": 5,
        "topics": ["Jenkins Setup", "Jenkins Plugins Ecosystem"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain installation and configuration of Jenkins. What are Jenkins plugins and explain any five popular plugins?",
        "sources": [("Winter 2025", "Q.4 OR (b)"), ("Summer 2026", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Jenkins** is a leading open-source, Java-based automation server widely used to orchestrate Continuous Integration and Continuous Delivery (CI/CD) pipelines. Because Jenkins follows a lightweight micro-kernel architecture, **Jenkins Plugins** (`.hpi`/`.jpi` extensions) supply virtually all integrations with source control systems, build tools, containers, cloud platforms, and reporting dashboards.

### 2. Detailed Explanation

#### A. Installation & Initial Configuration of Jenkins
1. **Verify Prerequisites (Java JDK):** Because Jenkins runs on the JVM, install **OpenJDK 17 or 21** (`java -version`).
2. **Install Jenkins Package (Linux / Windows / Docker):**
   - *Ubuntu/Debian:* Add Jenkins' official GPG key and APT repository, then run `sudo apt update && sudo apt install -y jenkins`.
   - *Docker Alternative:* `docker run -d -p 8080:8080 -p 50000:50000 -v jenkins_home:/var/jenkins_home jenkins/jenkins:lts`.
3. **Start & Enable the Service:** Run `sudo systemctl enable --now jenkins` (defaults to port `8080`).
4. **Unlock Jenkins Security Wizard:**
   - Open `http://<server-ip>:8080` in a browser.
   - Read the one-time initial password via `sudo cat /var/lib/jenkins/secrets/initialAdminPassword` and paste it into the setup screen.
5. **Install Suggested Plugins & Create Admin Account:**
   - Select **Install Suggested Plugins** to bootstrap Git, Pipeline, JUnit, and Credentials support, then create your primary Admin user and confirm the Jenkins URL.
6. **Global Tool & Credential Configuration (`Manage Jenkins`):**
   - Configure tool installations (**JDK, Git, Maven, NodeJS, Docker**) under *Manage Jenkins → Tools*, and securely store GitHub tokens or SSH keys under *Manage Jenkins → Credentials*.

#### B. Jenkins Plugins & Five Popular Plugins
Plugins extend Jenkins from a bare task scheduler into a full DevOps orchestrator via *Manage Jenkins → Plugins*:

1. **Git Plugin:** Integrates Jenkins with Git/GitHub/GitLab repositories—cloning branches, polling commits, and receiving instant push webhooks.
2. **Pipeline (Workflow) Plugin:** Enables **Pipelines-as-Code** via `Jenkinsfile` (both Declarative and Scripted Groovy pipelines) with multi-stage visualization and pause/approval steps.
3. **Docker Pipeline Plugin:** Allows `Jenkinsfile` stages to execute builds inside isolated Docker containers (`agent { docker { image 'node:20' } }`), build images, and push to registries.
4. **Blue Ocean Plugin:** Upgrades the classic Jenkins interface into a modern visual pipeline editor showing stage graphs, parallel branch execution, and clean failure logs.
5. **JUnit / SonarQube Scanner Plugin:** `JUnit` parses XML test outputs into interactive pass/fail trend charts; `SonarQube` automatically runs static code quality and vulnerability analysis gates.

### 3. Visual Architecture & 5-Plugin Reference Table

```text
[Install JDK 17/21] -> [Install & Start Jenkins :8080] -> [Unlock via initialAdminPassword]
        -> [Install Suggested Plugins] -> [Create Admin User] -> [Configure Tools & Credentials]
```

| Popular Jenkins Plugin | Category | Key DevOps Role |
|---|---|---|
| **Git Plugin** | Source Control | Clones repos, manages branches, triggers builds on webhooks |
| **Pipeline (Workflow)** | CI/CD Orchestration | Runs versioned `Jenkinsfile` multi-stage pipelines |
| **Docker Pipeline** | Containerization | Builds/runs/pushes Docker images inside pipeline stages |
| **Blue Ocean** | Visualization / UI | Interactive visual pipeline stage graph & editor |
| **JUnit / SonarQube** | Testing & Quality | Publishes test trend reports & static code quality gates |

### 4. Practical Configuration Example (`Jenkinsfile` Using Plugins)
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

### 5. Advantages & Challenges
- **Advantages:** 1,800+ plugins support nearly every tool on earth, completely free/open-source, works on-prem or cloud, and supports distributed Master–Agent builds.
- **Challenges:** Plugin version conflicts after upgrades, heavy memory usage on large masters, and manual plugin maintenance compared to SaaS tools like GitHub Actions.

### 6. Exam Memory Hook
- **6 Install Steps:** JDK → Install Jenkins → Start `:8080` → Unlock (`/var/lib/jenkins/secrets/initialAdminPassword`) → Install Suggested Plugins → Configure Tools & Credentials.
- **5 Must-Remember Plugins:** **Git, Pipeline (`Jenkinsfile`), Docker Pipeline, Blue Ocean, JUnit / SonarQube**.""",
        "examTip": "Include the exact unlock file path (`/var/lib/jenkins/secrets/initialAdminPassword`), the 6 setup steps, and 5 distinct plugins covering SCM, Pipeline, Docker, UI, and Test/Quality.",
    },
    {
        "id": "devops-11",
        "unitNumber": 14,
        "topics": ["DevSecOps Security Best Practices", "Compliance & Audit Automation"],
        "coreRelevance": 12,
        "primaryQuestion": "Describe key DevOps security best practices (DevSecOps), including compliance and audit automation in CI/CD pipelines.",
        "sources": [("Winter 2025", "Q.5 OR (a)"), ("Summer 2026", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**DevSecOps** (Development + Security + Operations) embeds security practices, vulnerability scanning, compliance enforcement, and auditability directly into every phase of the DevOps CI/CD pipeline rather than treating security as a manual bottleneck at the end. By **"shifting security left"**, teams catch flaws, misconfigurations, and compliance drift automatically before code reaches production.

### 2. Detailed Explanation

#### A. Key DevOps Security Best Practices
1. **Secrets Management & Zero Hardcoded Credentials:**
   - Never commit passwords, tokens, or `.env` files to Git or Dockerfiles. Use **HashiCorp Vault**, **AWS Secrets Manager**, or encrypted CI/CD secrets injected only at runtime, paired with **Gitleaks / TruffleHog** pre-commit secret scanners.
2. **Shift-Left Automated Code & Dependency Scanning (SAST + SCA):**
   - Run **Static Application Security Testing (SAST)** (`SonarQube`, `Semgrep`) on source code and **Software Composition Analysis (SCA)** (`Snyk`, `Dependabot`, `OWASP Dependency-Check`) on third-party packages on every Pull Request.
3. **Container & Infrastructure-as-Code (IaC) Scanning:**
   - Build minimal non-root Docker images (`distroless`/`alpine`, `USER nonroot`) and scan images with **Trivy** or **Docker Scout** plus Terraform/Kubernetes YAML checks (`Checkov`, `tfsec`) before pushing artifacts.
4. **Dynamic Testing (DAST) in Staging:**
   - Run automated black-box penetration checks (**OWASP ZAP**) against live staging endpoints to detect XSS, SQL injection, and broken authentication headers.
5. **Least Privilege, RBAC & Branch Protection:**
   - Enforce MFA/SSO, signed commits, mandatory Pull Request reviews on `main`, and strict **Role-Based Access Control (RBAC)** across Jenkins, registries, and Kubernetes service accounts.

#### B. Compliance & Audit Automation in Pipelines
6. **Policy-as-Code Guardrails:**
   - Express security/compliance rules declaratively in **Open Policy Agent (OPA)** or **Kyverno** (e.g., *"block any Kubernetes Pod running as `root` or pulling untrusted registries"*). Pipelines fail automatically on policy violations.
7. **Immutable Audit Trails & Evidence Collection:**
   - CI/CD platforms automatically log immutable metadata for every release—who committed (`git sha`), who approved the PR, SAST/CVE scan reports, cryptographic image signatures (**Sigstore Cosign**), and exact deployment timestamps—simplifying **SOC 2, ISO 27001, and HIPAA** audits.
8. **Continuous Infrastructure Compliance:**
   - Tools like **Chef InSpec**, **AWS Config**, and **CIS Benchmarks** continuously audit running cloud servers for open ports, unencrypted storage, or drifted permissions.

### 3. Visual DevSecOps Pipeline & Compliance Matrix

```text
[Code + Pre-Commit] --> [CI Build & SAST/SCA] --> [Image Build & Scan] --> [OPA Policy Gate] --> [Prod + Audit]
  (Gitleaks, MFA,         (SonarQube, Snyk,        (Trivy CVE Scan,        (OPA / Kyverno,       (Vault Secrets,
   Branch Protection)      OWASP Dep-Check)         Cosign Signature)       DAST OWASP ZAP)       InSpec, Logs)
```

| Security / Compliance Layer | Practice | Automated Tooling |
|---|---|---|
| **Secret Prevention** | Block committed keys & rotate runtime secrets | **Gitleaks**, **HashiCorp Vault** |
| **Code & Libraries** | SAST source checks + SCA CVE checks | **SonarQube**, **Snyk**, **Dependabot** |
| **Containers & IaC** | Non-root minimal images + CVE & YAML checks | **Trivy**, **Docker Scout**, **Checkov** |
| **Policy & Compliance** | Policy-as-Code enforcement & compliance auditing | **OPA**, **Kyverno**, **Chef InSpec** |
| **Audit Traceability** | Signed artifacts & immutable deployment logs | **Sigstore Cosign**, **ELK / CloudTrail** |

### 4. Practical Policy & Pipeline Gate Example
```yaml
# GitHub Actions DevSecOps Gate Example
- name: Secret Scan
  uses: gitleaks/gitleaks-action@v2

- name: Container Vulnerability Gate (Fail on CRITICAL CVEs)
  run: trivy image --exit-code 1 --severity CRITICAL myorg/api:${{ github.sha }}

- name: Sign Approved Image
  run: cosign sign --yes myorg/api:${{ github.sha }}
```

### 5. Advantages & Operational Balance
- **Advantages:** Cuts remediation cost dramatically by catching CVEs pre-merge, eliminates manual compliance spreadsheet prep, enforces consistent security standards across all teams, and protects customer data.
- **Challenge:** Must tune scan thresholds carefully so false positives don't stall urgent hotfixes.

### 6. Exam Memory Hook
- **Core Philosophy:** **"Shift Security Left"** (automate security at every CI/CD step).
- **5 Technical Gates:** *Secrets (Vault/Gitleaks), SAST (SonarQube), SCA (Snyk), Container Scan (Trivy), DAST (OWASP ZAP)*.
- **Compliance Automation:** **Policy-as-Code (OPA/Kyverno)** + **Signed Artifacts (Cosign)** + **Immutable CI/CD Audit Logs**.""",
        "examTip": "Explain **Shift-Left DevSecOps**, draw the pipeline with concrete tools at each gate (`Gitleaks`, `SonarQube`, `Snyk`, `Trivy`, `OWASP ZAP`, `OPA`), and explain **automated audit trails**.",
    },
    {
        "id": "devops-12",
        "unitNumber": 2,
        "topics": ["Git vs GitHub"],
        "coreRelevance": 11,
        "primaryQuestion": "Write a detailed note on GitHub. How is it different from Git?",
        "sources": [("Winter 2025", "Q.1 (b)")],
        "solution": r"""### 1. Introduction / Definition
**GitHub** is a cloud-based Git repository hosting and collaborative software development platform (founded in 2008 and acquired by Microsoft in 2018). Built on top of the **Git** distributed version control system, GitHub adds web-based repository management, **Pull Requests**, code reviews, issue tracking, and integrated CI/CD automation (**GitHub Actions**) so distributed teams can build software together.

### 2. Detailed Explanation of GitHub & Its Core Features
1. **Cloud Remote Repository Hosting:** Provides secure public and private cloud storage for Git repositories, serving as a team's central "single source of truth."
2. **Pull Requests (PRs) & Code Reviews:** Developers propose branch merges via Pull Requests where teammates review inline code diffs, leave review comments, and approve or request changes before merging into `main`.
3. **Forking & Open-Source Collaboration:** Anyone can *fork* a public repository into their own account, implement fixes independently, and submit a PR back upstream—powering the global open-source ecosystem.
4. **Project Planning (Issues, Milestones, GitHub Projects):** Tracks bugs, feature requests, Kanban boards, and sprint assignments linked directly to commits (`Fixes #42`).
5. **DevOps Automation (GitHub Actions & GitHub Pages):** Runs automated CI/CD workflows inside `.github/workflows/` and hosts static documentation or web apps directly from repositories via GitHub Pages.
6. **Built-In Supply Chain Security:** Features **Dependabot** (automated vulnerable dependency PRs), secret scanning, and branch protection rules.

### 3. Visual Architecture & Git vs. GitHub Comparison Table

```text
  [Developer Laptop (Local)]                     [GitHub Cloud Platform]
+---------------------------+                  +---------------------------+
| Local Working Code        |                  | Remote Origin Repo        |
| Local Git (.git history)  | === git push ==> | Pull Requests & Reviews   |
| (commit, branch, merge)   | <== git pull === | Issues & GitHub Actions   |
+---------------------------+                  +---------------------------+
```

| Comparison Point | Git | GitHub |
|---|---|---|
| **What It Is** | **Distributed Version Control System (DVCS)** software | **Cloud hosting & collaboration service** built around Git |
| **Where It Runs** | Installed **locally** on a developer's machine (CLI / GUI) | Hosted **online in the cloud** (SaaS / GitHub Enterprise) |
| **Primary Purpose** | Tracks file snapshots, commit history, branches & merges | Hosts remote repos + adds team collaboration, PRs & CI/CD |
| **Offline Usage** | Works **100% offline** (commits, branches, logs all local) | Requires **internet access** for Web UI, PRs, Issues, Actions |
| **Key Features** | `git init`, `add`, `commit`, `branch`, `merge`, `rebase` | Pull Requests, Code Reviews, Issues, Forks, GitHub Actions, Dependabot |
| **Creator / Licensing** | Created by **Linus Torvalds (2005)**; free open-source GPL | Commercial platform owned by **Microsoft** (free & paid plans) |
| **Competitors / Alternatives** | Subversion (SVN), Mercurial | GitLab, Bitbucket, Azure Repos |

### 4. Practical Working Collaboration Flow (Git + GitHub Together)
```bash
# 1. Local Git commands on developer machine (works offline)
git clone https://github.com/team/portal.git
git checkout -b feat/login-validation
# ... edit code ...
git add .
git commit -m "Add email validation on login form"

# 2. Push local Git branch to GitHub cloud for team review & CI
git push -u origin feat/login-validation
# -> On GitHub Web UI: Open Pull Request -> GitHub Actions runs tests -> Peer approves -> Merge!
```

### 5. Advantages & Limitations of GitHub
- **Advantages:** Streamlines team reviews via PRs, eliminates manual CI/CD server setup via GitHub Actions, provides strong community/open-source visibility, and automates security dependency updates.
- **Limitations:** Requires internet connectivity for collaboration features; proprietary cloud platform (though self-hosted GitHub Enterprise Server exists for strict on-prem compliance).

### 6. Exam Memory Hook
- **One-Line Distinction:** **Git** = local version-control tool/engine; **GitHub** = cloud platform hosting Git repos with **PRs, Issues, Forks, and GitHub Actions**.
- **Creator:** Git by **Linus Torvalds (2005)**; GitHub owned by **Microsoft**.
- Remember **Git works offline**, while **GitHub requires internet** for web collaboration.""",
        "examTip": "Define GitHub's 5 key collaboration/DevOps features (PRs, Forks, Issues, Actions, Dependabot) and present a clear **7-row Git vs GitHub comparison table**.",
    },
    {
        "id": "devops-13",
        "unitNumber": 1,
        "topics": ["Benefits & Challenges"],
        "coreRelevance": 10,
        "primaryQuestion": "Discuss the benefits and challenges of implementing DevOps in an organization.",
        "sources": [("Winter 2025", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
Implementing **DevOps** transforms how an organization plans, builds, tests, deploys, and operates software by uniting Development and IT Operations under shared ownership and automated CI/CD pipelines. While DevOps delivers dramatic gains in release speed and system reliability, transitioning away from traditional siloed workflows introduces significant cultural, architectural, and operational challenges.

### 2. Detailed Explanation

#### A. Key Benefits of Implementing DevOps
1. **Faster Time-to-Market & Deployment Frequency:** Automated CI/CD pipelines replace slow manual handoffs, enabling organizations to ship features and bug fixes in hours instead of quarterly release cycles.
2. **Higher Quality & Reduced Change Failure Rate:** Small, frequent commits tested automatically in CI catch defects early before reaching customers.
3. **Rapid Recovery (Lower MTTR):** Infrastructure as Code (`Terraform`/`Ansible`), versioned Docker images, and real-time observability allow teams to diagnose outages and roll back broken releases in minutes.
4. **Elimination of Dev vs. Ops Silos:** Shared accountability ("you build it, you run it") replaces finger-pointing between developers wanting speed and ops teams protecting stability.
5. **Consistent, Scalable Infrastructure:** Containers and declarative configs guarantee identical Dev, QA, Staging, and Production environments while supporting elastic cloud autoscaling.

#### B. Major Challenges of Implementing DevOps
1. **Cultural Resistance & Organizational Silos (Biggest Hurdle):** Legacy teams accustomed to rigid functional boundaries often resist cross-functional ownership, blameless postmortems, and agile collaboration.
2. **Legacy Monolithic Applications:** Tightly coupled legacy systems without automated tests or modular APIs are difficult to containerize or deploy continuously without costly re-architecting.
3. **Tool Sprawl & Steep Learning Curve:** Integrating Git, Jenkins/GitHub Actions, Docker, Kubernetes, Ansible, Terraform, and Prometheus creates high cognitive load and skill gaps across existing staff.
4. **Security & Compliance Balancing Act:** Accelerating release velocity without embedding automated DevSecOps controls can expose vulnerabilities or break strict enterprise audit rules.
5. **Upfront Investment & Test Automation Maintenance:** Building reliable CI test suites and cloud automation requires significant initial time, budget, and leadership backing before ROI appears.

### 3. Visual Summary: Benefits vs. Challenges Matrix

```text
[Siloed Traditional Model]                  [Unified DevOps Transformation]
Dev ("Throw code over wall") --X--> Ops      Dev <== Shared Automation, CI/CD, Observability ==> Ops
(Slow releases, blame games)                 (Fast velocity, shared reliability, lower MTTR)
```

| Dimension | DevOps Benefit | Implementation Challenge | Mitigation Strategy |
|---|---|---|---|
| **People & Culture** | Unified collaboration & shared ownership | Resistance to change & silo mindset | Executive sponsorship & blameless postmortems |
| **Architecture** | Microservices & portable containers | Legacy monoliths hard to split/automate | Gradual "Strangler Fig" modernization |
| **Tooling & Skills** | Automated end-to-end CI/CD & IaC | Tool overload & DevOps skill shortage | Standardize a core toolchain + upskill teams |
| **Security & Risk** | Fast rollbacks & automated CVE checks | Fear of unapproved rapid releases | Shift-left DevSecOps + Policy-as-Code |

### 4. Practical Organizational Adoption Example
Consider a mid-sized banking firm transitioning from bi-annual waterfall releases to DevOps:
- **Challenge Faced:** Developers feared production breakages while Ops rejected unvetted scripts, and legacy tests took 3 days manually.
- **Phased Solution:** The firm started with a single pilot microservice, standardized on Git + Jenkins + Docker, automated core API tests, and formed one cross-functional Dev+Ops squad. Release lead time dropped from 6 weeks to 2 days, proving ROI before scaling org-wide.

### 5. Strategic Guidelines for Successful Adoption
- Focus on **CALMS** (**Culture, Automation, Lean, Measurement, Sharing**) rather than blindly buying tools; prioritize cultural buy-in and automated testing first.

### 6. Exam Memory Hook
- **5 Benefits:** *Faster Time-to-Market, Fewer Failures, Lower MTTR, Shared Dev+Ops Ownership, Environment Consistency*.
- **5 Challenges:** *Cultural Resistance (#1!), Legacy Monoliths, Tool Complexity/Skill Gap, Security/Compliance Concerns, Upfront Cost*.
- Remember the **CALMS** framework (*Culture, Automation, Lean, Measurement, Sharing*).""",
        "examTip": "Explicitly emphasize that **cultural resistance**—not tooling—is the #1 DevOps adoption hurdle, and pair every challenge with a practical mitigation.",
    },
    {
        "id": "devops-14",
        "unitNumber": 2,
        "topics": ["SCM Importance"],
        "coreRelevance": 10,
        "primaryQuestion": "What is Source Code Management (SCM)? Explain its importance in DevOps and software development.",
        "sources": [("Winter 2025", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Source Code Management (SCM)**—commonly known as **Version Control** (e.g., **Git**, Mercurial, Subversion)—is the systematic practice of tracking, storing, versioning, branching, and coordinating changes to source code, configuration files, and documentation over time. In modern DevOps, SCM acts as the foundational **"single source of truth"** that initiates every automated CI/CD pipeline.

### 2. Detailed Explanation: Why SCM Is Essential in DevOps & Software Development

1. **Single Source of Truth for Code, Pipelines & Infrastructure:**
   - In DevOps, SCM stores not only application source code, but also **Pipelines-as-Code** (`Jenkinsfile`, `.github/workflows/*.yml`), **Container Definitions** (`Dockerfile`, `docker-compose.yml`), and **Infrastructure-as-Code** (`Terraform`, `Ansible` playbooks).
2. **Safe Parallel Collaboration via Branching & Merging:**
   - Multiple developers work concurrently on isolated feature, bugfix, and release branches without overwriting one another's work, merging cleanly via peer-reviewed Pull Requests.
3. **Automated Trigger for CI/CD Pipelines:**
   - Every `git push`, tag, or Pull Request triggers webhooks to Jenkins or GitHub Actions, starting automated compilation, unit tests, security scans, and deployments seamlessly.
4. **Complete Traceability & Audit Compliance:**
   - Every commit logs an immutable record answering **Who** changed **What**, **When**, and **Why** (commit message & linked ticket)—critical for debugging regressions and passing SOC 2/ISO audits.
5. **Instant Disaster Recovery & Rollbacks:**
   - If a new feature breaks production, developers can immediately inspect diffs (`git diff`, `git blame`) and cleanly revert back to a verified prior commit or release tag (`git revert` / `git checkout`).
6. **Code Review & Knowledge Sharing:**
   - Pull Request reviews inside SCM platforms catch architectural flaws and security bugs early while spreading codebase familiarity across the team.

### 3. Visual SCM-to-DevOps Pipeline Integration & Tool Types

```text
[Dev A: feat/auth] ---\
                       +--> [Central SCM (Git/GitHub)] --(Webhook)--> [CI/CD Build & Test] --> [Deploy]
[Dev B: fix/cart]  ---/     (History, Diffs, Audit, IaC)
```

| SCM Model | How It Works | Examples | Fit for DevOps |
|---|---|---|---|
| **Centralized VCS (CVCS)** | Single central server stores version history; clients check out files | Subversion (SVN), Perforce | Limited offline support; single point of failure |
| **Distributed VCS (DVCS)** | Every developer clones full repository history locally + syncs remotes | **Git**, Mercurial | **Industry standard**; ultra-fast local branching & offline commits |

### 4. Practical DevOps SCM Workflow Example
1. A developer creates a short-lived feature branch from `main` (`git switch -c feat/discount-api`).
2. Commits both API code changes and updated `Dockerfile` / unit tests to Git.
3. Pushes to GitHub (`git push`) and opens a Pull Request; branch protection rules require **1 peer review approval + passing CI checks** before merging.
4. Upon merge to `main`, GitHub tags `v1.8.0` and triggers automated deployment—providing full end-to-end traceability from code commit to production container.

### 5. Advantages & Best Practices
- **Advantages:** Eliminates manual file-copy backups (`final_v2_REAL.zip`), prevents conflicting edits, accelerates onboarding, and enables **GitOps** (using Git as the declarative controller for Kubernetes state).
- **Best Practices:** Keep commits atomic with clear messages, never commit secrets or large binaries, and enforce protected `main` branches.

### 6. Exam Memory Hook
- **SCM = Version Control (e.g., Git)** tracking code, config, and IaC history.
- **6 Key Roles in DevOps:** *Single Source of Truth (Code+IaC), Parallel Branching, CI/CD Webhook Trigger, Full Audit Trail, Instant Rollbacks, Peer Code Reviews*.
- Know **CVCS (SVN)** vs **DVCS (Git)**.""",
        "examTip": "Highlight that in DevOps, SCM stores **Code + Pipelines-as-Code + Infrastructure-as-Code**, and acts as the **automated webhook trigger** for CI/CD.",
    },
    {
        "id": "devops-15",
        "unitNumber": 9,
        "topics": ["Docker Architecture"],
        "coreRelevance": 11,
        "primaryQuestion": "What is Docker? Explain its architecture and key components.",
        "sources": [("Winter 2025", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker** is an open-source containerization platform that automates building, packaging, shipping, and running applications inside lightweight, portable **containers**. It implements a decoupled **client–server architecture** in which the **Docker Client (`docker` CLI)** sends REST API commands to a persistent background **Docker Daemon (`dockerd`)** that manages images, containers, networks, and storage volumes.

### 2. Detailed Explanation of Key Architectural Components
1. **Docker Client (`docker` CLI):**
   - The primary command-line (or desktop UI) tool users type commands into (`docker build`, `docker pull`, `docker run`).
   - Sends user requests over a UNIX socket or TCP REST API to either a local or remote Docker Daemon.
2. **Docker Daemon (`dockerd`):**
   - Persistent background service running on the Docker Host. Acts as Docker's control engine—listening for REST API calls, building images from `Dockerfile`s, pulling/pushing images, and orchestrating container networks and volumes.
3. **containerd & runc (Runtime Layer):**
   - `dockerd` delegates container lifecycle management to **`containerd`**, which invokes **`runc`** (the low-level OCI runtime) to configure Linux kernel **namespaces** and **cgroups** and launch each container process.
4. **Docker Host:**
   - The physical or virtual machine hosting the Docker Daemon, cached local Docker Images, and running Docker Containers.
5. **Docker Objects (Images, Containers, Volumes, Networks):**
   - **Images:** Read-only layered software templates.
   - **Containers:** Runnable isolated instances with a thin writable top layer.
   - **Volumes:** Persistent storage persisting beyond container restarts.
   - **Networks:** Virtual `bridge`, `host`, or `overlay` communication fabrics.
6. **Docker Registry:**
   - Remote storage repository storing versioned images (e.g., **Docker Hub**, AWS ECR, GHCR) accessed via `docker push` and `docker pull`.

### 3. Visual Architecture Diagram & Workflow Summary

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

| Architecture Component | Responsibility |
|---|---|
| **Docker Client** | Parses CLI commands and sends REST API calls to `dockerd` |
| **Docker Daemon (`dockerd`)** | Manages images, containers, networks, volumes, and API requests |
| **`containerd` / `runc`** | Supervises container lifecycle and spawns OCI Linux namespaces/cgroups |
| **Docker Registry** | Stores and distributes public/private container images |

### 4. Step-by-Step Execution Flow (`Build → Pull → Run`)
1. **`docker build -t web:1.0 .`:** Client sends build context + `Dockerfile` to `dockerd`, which executes instructions top-to-bottom into layered image `web:1.0`.
2. **`docker pull redis:alpine`:** Client asks `dockerd` for `redis:alpine`; `dockerd` fetches missing layers from Docker Hub into local storage.
3. **`docker run -d -p 6379:6379 redis:alpine`:** `dockerd` instructs `containerd`/`runc` to create a writable container layer, attach virtual bridge networking, and start the Redis server process.

### 5. Advantages & DevOps Role
- **Advantages:** Consistent environment across laptops and cloud servers, sub-second startup, efficient layered disk sharing, and seamless integration into Jenkins/GitHub Actions/Kubernetes pipelines.

### 6. Exam Memory Hook
- **Architecture Pattern:** **Client–Server** (`Docker CLI` → REST API → `dockerd` → `containerd/runc` ↔ `Registry`).
- **4 Core Objects:** *Images, Containers, Volumes, Networks*.
- **3 Workflows:** `docker build`, `docker pull`, `docker run`.""",
        "examTip": "Draw the complete **Client → Host (`dockerd` + `containerd/runc` + Images/Containers) ↔ Registry** diagram and walk through `build`, `pull`, and `run`.",
    },
    {
        "id": "devops-16",
        "unitNumber": 6,
        "topics": ["Automated Testing Jobs", "Jenkins Pipeline Triggers"],
        "coreRelevance": 10,
        "primaryQuestion": "Write a step-by-step process to configure a Jenkins job for automated testing.",
        "sources": [("Winter 2025", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
Automating builds and tests in **Jenkins** ensures that every code commit pushed to version control is compiled and verified against an automated test suite (**JUnit, PyTest, Jest, or Selenium**) without manual intervention. Configuring an automated testing job in Jenkins connects **Source Code Management (Git)**, **Build Triggers**, **Test Execution Steps**, and **Post-Build Test Reporting** into a repeatable quality gate.

### 2. Detailed Step-by-Step Configuration Process

1. **Step 1 — Verify Required Plugins & Tools:**
   - Open **Manage Jenkins → Plugins** and ensure **Git Plugin**, **JUnit Plugin** (for test reports), and language build plugins (Maven/NodeJS) are installed.
   - Under **Manage Jenkins → Tools**, register tool paths (e.g., `JDK 17`, `Maven`, `Git`).
2. **Step 2 — Create a New Jenkins Job:**
   - From the Jenkins Dashboard, click **+ New Item**, enter a descriptive name (e.g., `ecommerce-auto-test`), select **Freestyle project** (or **Pipeline** for a `Jenkinsfile`), and click **OK**.
3. **Step 3 — Configure Source Code Management (SCM):**
   - Under **Source Code Management**, choose **Git**, paste the Repository URL (`https://github.com/org/app.git`), select stored credentials if private, and specify the branch (`*/main`).
4. **Step 4 — Configure Automated Build Triggers:**
   - Select **GitHub hook trigger for GITScm polling** (instant trigger on push via webhook) or **Poll SCM** with a cron expression like `H/5 * * * *` (checks Git every 5 minutes).
5. **Step 5 — Define Build Environment & Test Execution Steps:**
   - Scroll to **Build Steps → Add build step → Execute shell** (Linux) or **Execute Windows batch command** (or *Invoke top-level Maven targets*):
     ```bash
     # Example for Python / PyTest
     pip install -r requirements.txt
     pytest --junitxml=test-reports/results.xml
     ```
     *(For Java/Maven: `mvn clean test`; for Node.js: `npm ci && npm test -- --ci --reporters=default --reporters=jest-junit`.)*
6. **Step 6 — Configure Post-Build Test Reports & Notifications:**
   - Under **Post-build Actions**, add **Publish JUnit test result report** and enter the XML report path (`test-reports/*.xml`).
   - Optionally add **E-mail Notification** or **Slack Notification** to alert developers immediately if any test fails.
7. **Step 7 — Save, Trigger & Inspect Results:**
   - Click **Save**, test manually via **Build Now**, inspect live execution in **Console Output**, and review the **Test Result Trend** graph across builds.

### 3. Visual Jenkins Job Flow & Declarative Alternative

```text
[Git Push / Webhook] -> [Jenkins Job Triggered] -> [Git Checkout]
   -> [Install Deps & Run Tests] -> [Generate JUnit XML] -> [Publish Trend Graph & Notify Team]
```

| Jenkins Section | Setting Configured | Purpose |
|---|---|---|
| **Source Code Management** | Git URL + Branch (`*/main`) + Credentials | Pulls latest code cleanly into workspace |
| **Build Triggers** | GitHub Webhook or `Poll SCM (H/5 * * * *)` | Automates test run on new commits |
| **Build Steps** | `mvn test` / `pytest --junitxml=...` | Compiles project and executes test suite |
| **Post-build Actions** | `Publish JUnit test result report` + Slack/Email | Visualizes pass/fail history & notifies devs |

### 4. Pipeline-as-Code (`Jenkinsfile`) Equivalent Example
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
            echo 'Build failed! Sending alert to developers.'
        }
    }
}
```

### 5. Advantages & Best Practices
- **Advantages:** Blocks broken commits immediately, preserves historical pass/fail test trends, removes manual QA testing delays, and enforces uniform test environments.
- **Best Practice:** Prefer **GitHub Webhooks** over frequent SCM polling to avoid wasted server checks, and keep test suites fast (< 10 mins) so developers get near-instant feedback.

### 6. Exam Memory Hook
- **7 UI Steps:** Plugins/Tools → New Item → SCM (Git) → Triggers (Webhook/Poll SCM) → Build Step (Shell/Maven/PyTest) → Post-Build (`Publish JUnit report` + Notifications) → Save & Build Now.
- Always generate **XML test reports** (`--junitxml`) so Jenkins renders the **Test Result Trend** chart.""",
        "examTip": "Walk sequentially through the exact Jenkins sections (**New Item → SCM → Build Triggers → Build Steps → Post-Build JUnit Report**) and include a brief `Jenkinsfile` example.",
    },
    {
        "id": "devops-17",
        "unitNumber": 13,
        "topics": ["ELK Stack Architecture"],
        "coreRelevance": 10,
        "primaryQuestion": "Discuss the ELK stack architecture for centralized logging and monitoring.",
        "sources": [("Winter 2025", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
The **ELK Stack** (now evolved into the **Elastic Stack** with **Beats**) is the most widely adopted open-source platform for **centralized log aggregation, parsing, full-text search, and real-time operational monitoring**. It combines **Elasticsearch** (distributed search & analytics engine), **Logstash** (data ingestion & transformation pipeline), **Kibana** (web visualization dashboard), and lightweight **Beats** shippers.

### 2. Detailed Explanation of ELK Architecture Components

1. **Beats (Data Shippers — e.g., Filebeat, Metricbeat):**
   - Lightweight, low-footprint agents installed on servers, VMs, or Kubernetes nodes.
   - `Filebeat` tails application/Docker log files (`stdout`), while `Metricbeat` collects host/container CPU & memory metrics, forwarding them reliably to Logstash or Elasticsearch.
2. **Logstash (Collect, Parse & Transform Pipeline):**
   - Server-side ETL data-processing pipeline organized into three stages:
     - **Input:** Receives logs from Filebeat, Kafka, syslog, or HTTP webhooks.
     - **Filter:** Parses messy unstructured raw log lines into structured JSON fields using **Grok patterns**, enriches GeoIP metadata, or drops noisy lines.
     - **Output:** Forwards clean structured JSON events into Elasticsearch.
3. **Elasticsearch (Store, Index & Search Engine):**
   - Distributed, RESTful NoSQL search and analytics engine built on **Apache Lucene**.
   - Stores logs as JSON documents inside partitioned **shards** with replicas for high availability, enabling sub-second full-text search and metric aggregations across terabytes of logs.
4. **Kibana (Visualize, Query & Alert):**
   - Interactive web UI sitting on top of Elasticsearch.
   - Allows DevOps engineers to query logs with **Kibana Query Language (KQL)**, build live error-rate and traffic dashboards, track anomaly spikes, and trigger Slack/email alerts.

### 3. Visual Architecture Diagram & Component Table

```text
+--------------------+     +-----------------------+     +-------------------+     +------------------+
| App / Containers / | --> | Logstash (ETL)        | --> |   Elasticsearch   | --> |     Kibana       |
| Filebeat / Beats   |     | [Input->Filter->Out]  |     | (Distributed JSON |     | (Dashboards, KQL |
| (Shippers)         |     | (Grok JSON Parsing)   |     |  Index & Search)  |     |  Search & Alerts)|
+--------------------+     +-----------------------+     +-------------------+     +------------------+
```

| ELK Component | Core Role | Input / Output |
|---|---|---|
| **Beats (`Filebeat`)** | Lightweight edge log/metric shipper | Reads host/container logs $\to$ sends to Logstash |
| **Logstash** | Parsing, Grok regex structuring, enrichment | Raw text logs $\to$ structured JSON documents |
| **Elasticsearch** | Distributed indexing, storage & search engine | Stores JSON docs across shards; serves REST queries |
| **Kibana** | Web analytics, dashboards & alerting UI | Queries Elasticsearch; renders live graphs & logs |

### 4. Practical Working Pipeline Example (Logstash `logstash.conf`)
Suppose an NGINX container emits raw access logs. Filebeat ships them to Logstash, which parses them cleanly before indexing into Elasticsearch:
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
Engineers then open **Kibana (`http://localhost:5601`)** and search `response >= 500` to pinpoint failing endpoints across 50 containers in seconds!

### 5. Advantages & Challenges
- **Advantages:** Centralizes ephemeral container/microservice logs in one searchable portal, provides millisecond search via inverted indexes, scales horizontally, and supports rich real-time dashboards.
- **Challenges:** Elasticsearch and Logstash consume significant JVM heap RAM at scale; requires Index Lifecycle Management (ILM) to archive or delete old logs before disks fill up.

### 6. Exam Memory Hook
- **ELK = Elasticsearch + Logstash + Kibana** (+ **Beats** = Elastic Stack).
- **Flow:** `Filebeat (Ship)` $\to$ `Logstash (Input / Filter-Grok / Output)` $\to$ `Elasticsearch (Index & Search)` $\to$ `Kibana (Visualize & Alert)`.
- Remember Logstash's **3 pipeline stages**: *Input → Filter → Output*.""",
        "examTip": "Draw the 4-stage pipeline (`Filebeat → Logstash [Input/Filter/Output] → Elasticsearch → Kibana`) and explain **Grok parsing** in Logstash.",
    },
    {
        "id": "devops-18",
        "unitNumber": 1,
        "topics": ["DevOps Objectives"],
        "coreRelevance": 10,
        "primaryQuestion": "Define DevOps. What are its key objectives in modern software development?",
        "sources": [("Summer 2026", "Q.1 (a)")],
        "solution": r"""### 1. Introduction / Definition
**DevOps** (a portmanteau of **Development** and **Operations**) is a collaborative software engineering **culture, set of practices, and automated toolchain** that integrates software development (Dev), quality assurance (QA), and IT operations (Ops) across the entire software delivery lifecycle. Its overarching goal is to shorten the systems development lifecycle while delivering features, fixes, and updates frequently, reliably, and securely in close alignment with business objectives.

### 2. Detailed Explanation: Six Key Objectives of DevOps

1. **Accelerate Deployment Frequency & Time-to-Market:**
   - Replace slow manual release gates with automated CI/CD pipelines so organizations deliver new features and security patches rapidly to users.
2. **Shorten Lead Time for Changes:**
   - Streamline the journey from code commit (`git push`) to live production execution through automated testing, container packaging, and declarative deployments.
3. **Improve Software Quality & Lower Change Failure Rate:**
   - Embed automated unit/integration tests and static code/security analysis (**DevSecOps**) directly into CI pipelines so defects are blocked before production.
4. **Minimize Mean Time to Recovery (MTTR):**
   - Achieve rapid resilience via immutable container rollbacks, Infrastructure as Code (IaC), self-healing orchestrators (Kubernetes), and centralized monitoring/alerting (Prometheus, ELK).
5. **Break Down Organizational Silos & Foster Shared Ownership:**
   - Unite traditionally conflicting Dev (*"ship features fast"*) and Ops (*"keep servers unchanged"*) teams around shared SLAs, blameless postmortems, and cross-functional collaboration.
6. **Ensure Environment Consistency & Elastic Scalability:**
   - Eliminate *"it works on my machine"* failures using Docker containers, Ansible/Terraform IaC, and Kubernetes autoscaling across dev, staging, and cloud environments.

### 3. Visual: Agile vs. DevOps & DORA Objectives Table

```text
Traditional Silos:  [Dev] --(Manual Handoff)--> [QA] --(Ticket Queue)--> [Ops]
DevOps Culture:     [Unified Cross-Functional Team: Plan -> Code -> CI/CD -> Operate -> Monitor]
```

| DORA Performance Objective | What DevOps Targets | Practices / Tools Enabling It |
|---|---|---|
| **Deployment Frequency** | Ship smaller updates more often | GitHub Actions, Jenkins, Continuous Deployment |
| **Lead Time for Changes** | Minutes/hours from commit to production | Automated testing, Docker, Kubernetes |
| **Change Failure Rate** | Fewer broken production releases | Automated CI tests, SAST/Trivy, Canary releases |
| **Mean Time to Recovery (MTTR)** | Fast recovery from outages | Prometheus/ELK monitoring, `kubectl rollout undo` |

### 4. Practical Industry Contrast Example
- **Before DevOps:** A retail web company deploys once every 3 months over a weekend downtime window; merging 90 days of developer code causes 48 hours of bug firefighting.
- **With DevOps Objectives Applied:** Small daily commits flow through automated Jenkins tests, Docker builds, and rolling Kubernetes deployments with zero downtime—cutting deployment time to 8 minutes and slashing production incidents by over 70%.

### 5. Strategic Value & Caveats
- **Value:** Drives higher customer satisfaction, lower operational toil, better cloud cost efficiency, and faster innovation.
- **Caveat:** DevOps is **not** simply installing Docker or Jenkins—buying tools without cultural collaboration, automated tests, and blameless feedback yields limited improvement.

### 6. Exam Memory Hook
- **Definition:** Uniting **Dev + Ops** via culture + automation across the entire lifecycle.
- **6 Key Objectives:** *Faster Delivery, Shorter Lead Time, Higher Quality/Lower Failures, Rapid Recovery (MTTR), Cross-Team Collaboration, Consistent/Scalable Infrastructure*.
- Remember the **4 DORA Metrics**: *Deployment Frequency, Lead Time, Change Failure Rate, MTTR*.""",
        "examTip": "Define DevOps as **Culture + Practices + Automation** (not just tools), and structure the 6 objectives cleanly around the **4 DORA Metrics** and **Dev+Ops collaboration**.",
    },
    {
        "id": "devops-19",
        "unitNumber": 1,
        "topics": ["DevOps Lifecycle"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain the DevOps lifecycle and describe the major stages involved in it.",
        "sources": [("Summer 2026", "Q.1 (b)")],
        "solution": r"""### 1. Introduction / Definition
The **DevOps Lifecycle** is a continuous, iterative workflow—commonly depicted as an **infinity loop**—consisting of **8 interconnected stages** spanning software creation (**Plan, Code, Build, Test**) and operational delivery (**Release, Deploy, Operate, Monitor**). Instead of ending when software ships, live operational telemetry continuously feeds insights back into planning the next iteration.

### 2. Detailed Explanation of the 8 DevOps Lifecycle Stages

1. **Stage 1 — Plan:**
   - Product owners, developers, and ops collaborate to define requirements, user stories, sprint backlogs, and release goals.
   - *Tools:* Jira, GitHub Projects, Trello, Confluence.
2. **Stage 2 — Code:**
   - Developers write application source code, unit tests, and Infrastructure-as-Code (`Dockerfile`, Terraform) collaboratively using version control and peer Pull Requests.
   - *Tools:* Git, GitHub, GitLab, Bitbucket, VS Code.
3. **Stage 3 — Build:**
   - Every commit automatically compiles code, resolves dependencies, and packages deployable artifacts or immutable container images.
   - *Tools:* Maven, Gradle, npm, Docker, GitHub Actions.
4. **Stage 4 — Test (Continuous Testing):**
   - Automated unit, integration, API, UI, performance, and security scans verify code quality without manual bottlenecks.
   - *Tools:* JUnit, PyTest, Selenium, SonarQube, Trivy.
5. **Stage 5 — Release:**
   - Verified artifacts/images are version-tagged, approved (if Continuous Delivery), and stored in artifact/container registries ready for deployment.
   - *Tools:* Jenkins, GitHub Actions, Docker Hub, JFrog Artifactory.
6. **Stage 6 — Deploy (Continuous Deployment):**
   - Infrastructure is provisioned and releases roll out seamlessly to staging/production using zero-downtime strategies (Rolling, Blue-Green, Canary).
   - *Tools:* Kubernetes, Ansible, Terraform, Helm, ArgoCD.
7. **Stage 7 — Operate:**
   - Manages live production availability, auto-scaling, load balancing, backups, and runtime security across server clusters.
   - *Tools:* Kubernetes, AWS/Azure/GCP, NGINX.
8. **Stage 8 — Monitor (Continuous Monitoring & Feedback):**
   - Aggregates logs, metrics, and user behavior analytics to detect anomalies, trigger instant alerts/rollbacks, and guide the next **Plan** cycle.
   - *Tools:* Prometheus, Grafana, ELK Stack (Elasticsearch, Logstash, Kibana).

### 3. Visual Infinity Loop Diagram & Stage-Tool Matrix

```text
         +--- [1. PLAN] ---> [2. CODE] ---> [3. BUILD] ---+
         |                                                v
  [8. MONITOR]                                        [4. TEST]
         ^                                                |
         |                                                v
         +--- [7. OPERATE] <-- [6. DEPLOY] <-- [5. RELEASE]
    (Continuous Feedback Loop connects Monitor right back into Plan)
```

| Lifecycle Phase | Loop Half | Primary Goal | Representative Tools |
|---|---|---|---|
| **1. Plan** | Dev (Left) | Define user stories & backlog | Jira, GitHub Issues |
| **2. Code** | Dev (Left) | Versioned coding & PR reviews | Git, GitHub, GitLab |
| **3. Build** | Dev (Left) | Compile & build container images | Maven, Docker |
| **4. Test** | Dev (Left) | Automated unit, E2E & security tests | JUnit, PyTest, Selenium, SonarQube |
| **5. Release** | Ops (Right) | Stage, tag & store verified artifacts | Jenkins, Docker Hub, Nexus |
| **6. Deploy** | Ops (Right) | Automated IaC & zero-downtime rollout | Kubernetes, Ansible, Terraform |
| **7. Operate** | Ops (Right) | Manage runtime scale & uptime | Kubernetes, AWS/Azure |
| **8. Monitor** | Ops (Right) | Observe logs/metrics & feed back | Prometheus, Grafana, ELK Stack |

### 4. End-to-End Lifecycle Walkthrough Example
1. Team logs a *"UPI Wallet Checkout"* story in **Jira (Plan)**.
2. Developer implements the feature on a Git branch and opens a PR (**Code**).
3. **Jenkins** builds the Docker image (**Build**) and runs PyTest + Trivy scans (**Test**).
4. Passing image `checkout:v2.4` is tagged and pushed to Docker Hub (**Release**).
5. **Kubernetes** performs a rolling update (**Deploy**) and autoscales under load (**Operate**).
6. **Prometheus + Grafana** track latency and alert or feed performance insights into next sprint (**Monitor → Plan**).

### 5. Benefits of the Continuous Loop
- **Benefits:** Eliminates handoff delays, enforces consistent quality checks at every stage, and connects live user feedback directly back to engineering planning.

### 6. Exam Memory Hook
- **8 Stages in Exact Order:** **Plan → Code → Build → Test → Release → Deploy → Operate → Monitor**.
- **Left Loop (Dev):** Plan, Code, Build, Test | **Right Loop (Ops):** Release, Deploy, Operate, Monitor.
- Always draw the **Infinity Loop** showing **Monitor feeding back into Plan** and list 1–2 tools per stage.""",
        "examTip": "Draw the **8-stage Infinity Loop** (`Plan → Code → Build → Test → Release → Deploy → Operate → Monitor`) and populate a clean table mapping 1–2 real tools per stage.",
    },
    {
        "id": "devops-20",
        "unitNumber": 2,
        "topics": ["Branching, Merging & Conflict Resolution"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain branching, merging, and conflict resolution in Git with examples.",
        "sources": [("Summer 2026", "Q.2 (b)")],
        "solution": r"""### 1. Introduction / Definition
In **Git**, **branching** creates an independent, lightweight pointer to a line of development so engineers can build features or fix bugs in isolation without breaking the stable `main` branch. **Merging** integrates commits from one branch back into another, while **conflict resolution** reconciles competing edits whenever two branches modify the exact same lines of the same file.

### 2. Detailed Explanation

#### A. Branching in Git
1. **How Branches Work Internally:** Unlike older VCSs that copy entire directories, a Git branch is simply a tiny 41-byte file storing the SHA-1 hash of a commit—making creating and switching branches nearly instantaneous.
2. **DevOps Branching Strategies:** Common workflows include **GitHub Flow** (`main` + short-lived feature branches merged via PRs) and **GitFlow** (`main`, `develop`, `feature/*`, `release/*`, `hotfix/*`).

#### B. Merging Strategies in Git
3. **Fast-Forward Merge:** Occurs when the target branch (`main`) has **not** received any new commits since the feature branch split off. Git simply moves the `main` pointer forward cleanly without creating an extra merge commit.
4. **Three-Way Merge:** Occurs when both `main` and `feature` have diverged with independent commits. Git finds their common ancestor commit, combines changes from both tips, and records a new **Merge Commit** with two parents.

#### C. Merge Conflict Resolution
5. **When Conflicts Occur:** Git automatically merges edits to different files or different lines—but pauses and raises a **merge conflict** if two branches altered the **same line(s)** of a file or one branch deleted a file that another modified.
6. **Conflict Markers & Resolution Steps:** Git inserts `<<<<<<<`, `=======`, and `>>>>>>>` markers inside the conflicted file. The developer edits the file to keep the desired final code, deletes the marker lines, stages (`git add`), and commits (`git commit`) to finalize the merge.

### 3. Visual Branch/Merge Diagram & Conflict Anatomy

```text
Fast-Forward Merge:               Three-Way Merge (Diverged Histories):
C0 --- C1 --- C2 (main)           C0 --- C1 --- C3 (main)
              \                           \          \
               C3 --- C4 (feat)            C2 --- C4 (feat) ---> [M: Merge Commit]
(main pointer moves to C4)
```

| Operation | Git Command | Effect |
|---|---|---|
| **List / Create Branch** | `git branch` / `git switch -c feat-x` | Creates and switches to isolated branch |
| **Merge Branch** | `git switch main && git merge feat-x` | Integrates `feat-x` commits into `main` |
| **Abort Bad Merge** | `git merge --abort` | Restores pre-merge state cleanly |
| **Complete Conflict Fix** | `git add <file> && git commit` | Stages resolved file & writes merge commit |

### 4. Step-by-Step Working Example (Branch → Merge → Resolve Conflict)

1. **Create a branch & make changes:**
   ```bash
   git switch -c feature-port          # Create & switch to new branch
   # Edit config.js: const PORT = 9000;
   git commit -am "Update app port to 9000"
   ```
2. **Meanwhile, another commit updates `main` (`const PORT = 8080;`):**
   ```bash
   git switch main
   # Commit on main changed the exact same line -> const PORT = 8080;
   git merge feature-port
   # Output: CONFLICT (content): Merge conflict in config.js
   ```
3. **Inspect & Edit Conflict Markers inside `config.js`:**
   ```javascript
   <<<<<<< HEAD
   const PORT = 8080;
   =======
   const PORT = 9000;
   >>>>>>> feature-port
   ```
   Edit `config.js` to keep the agreed value (`const PORT = 9000;`) and **remove all `<<<<<<<`, `=======`, `>>>>>>>` lines**.
4. **Finalize Merge & Clean Up:**
   ```bash
   git status                         # Verify conflict is resolved
   git add config.js
   git commit -m "Merge feature-port: standardize PORT to 9000"
   git branch -d feature-port         # Delete merged feature branch
   ```

### 5. Advantages & Best Practices
- **Advantages:** Enables risk-free parallel development, protects production `main`, and cleanly preserves project history.
- **Best Practices:** Keep feature branches small and short-lived, pull/rebase `main` frequently to spot conflicts early, and protect `main` with mandatory CI checks before merging.

### 6. Exam Memory Hook
- **2 Merge Types:** **Fast-Forward** (linear history, no merge commit) vs **Three-Way Merge** (diverged branches, creates merge commit).
- **Conflict Markers:** `<<<<<<< HEAD` | `=======` | `>>>>>>> branch-name`.
- **Resolution Flow:** `git merge` (conflict) $\to$ edit file & delete markers $\to$ `git add` $\to$ `git commit`.""",
        "examTip": "Draw both **Fast-Forward vs Three-Way Merge** commit graphs, show the exact `<<<<<<< HEAD` / `=======` / `>>>>>>>` conflict block, and write the `git add` + `git commit` resolution steps.",
    },
    {
        "id": "devops-21",
        "unitNumber": 10,
        "topics": ["Dockerfile Purpose & Instructions"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain the purpose and structure of a Dockerfile. How does it help in automating the image creation process?",
        "sources": [("Summer 2026", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
A **`Dockerfile`** is a plain-text, declarative script written using a simple Domain-Specific Language (DSL) containing ordered instructions that the **Docker Daemon (`dockerd`)** executes top-to-bottom to automatically assemble a reproducible **Docker Image**. In essence, a `Dockerfile` is the human-readable **"source code"** of a Docker image.

### 2. Detailed Explanation

#### A. Purpose & Structure of a `Dockerfile`
1. **Top-to-Bottom Layered Execution:** Every instruction (`FROM`, `RUN`, `COPY`) creates a new immutable filesystem layer stacked over the previous one.
2. **Essential `Dockerfile` Instructions:**
   - **`FROM`:** Must be the first non-comment instruction; selects the base OS or language runtime image (`python:3.12-alpine`, `node:20-slim`).
   - **`WORKDIR`:** Sets the active directory inside the container for subsequent `COPY`, `RUN`, and `CMD` instructions.
   - **`COPY` / `ADD`:** Copies application source files and dependency manifests from the host build context into the image (`COPY` is preferred for plain files; `ADD` also handles archives/URLs).
   - **`RUN`:** Executes shell commands during **build time** (installing OS packages, `pip install`, `npm ci`) and commits the result into an image layer.
   - **`ENV` & `EXPOSE`:** Sets default environment variables and documents the container's listening network port.
   - **`CMD` vs. `ENTRYPOINT`:** Defines the executable command run at **container startup** (`CMD` provides default arguments that `docker run` can override; `ENTRYPOINT` sets the fixed main binary).

#### B. How `Dockerfile` Automates Image Creation
3. **Single-Command Reproducible Builds (`docker build`):** Replaces error-prone manual VM setup docs with one deterministic build command that generates identical images on laptops, Jenkins, and GitHub Actions.
4. **Smart Layer Caching:** Docker caches unmodified layers. Ordering `COPY requirements.txt` + `RUN pip install` *before* `COPY . .` ensures dependencies aren't re-downloaded when only source code edits occur—making CI builds dramatically faster.
5. **Version Control & Code Review:** Stored in Git alongside application code, every environment dependency change is tracked, diffed, and peer-reviewed.

### 3. Dockerfile Instruction Reference & Layer Diagram

```text
+-----------------------------------+
| Layer 4: CMD ["python", "app.py"] |  <- Runtime startup command
+-----------------------------------+
| Layer 3: COPY . .                 |  <- Application source code (changes often)
+-----------------------------------+
| Layer 2: RUN pip install -r reqs  |  <- Dependencies (cached unless reqs change!)
+-----------------------------------+
| Layer 1: FROM python:3.12-alpine  |  <- Minimal read-only base image
+-----------------------------------+
```

| Instruction | Runs At | Purpose | Example |
|---|---|---|---|
| **`FROM`** | Build time | Sets base image | `FROM node:20-alpine` |
| **`WORKDIR`** | Build/Runtime | Sets working directory | `WORKDIR /app` |
| **`COPY`** | Build time | Copies local files into image | `COPY package*.json ./` |
| **`RUN`** | Build time | Executes install/compile step | `RUN npm ci --only=production` |
| **`ENV` / `EXPOSE`** | Runtime | Sets env defaults / documents port | `ENV PORT=3000` / `EXPOSE 3000` |
| **`USER`** | Runtime | Switches away from root for security | `USER appuser` |
| **`CMD` / `ENTRYPOINT`** | Runtime | Launches app when container starts | `CMD ["node", "server.js"]` |

### 4. Practical Working Example (Python Flask App)
```dockerfile
# 1. Base runtime image
FROM python:3.12-alpine

# 2. Working directory inside container
WORKDIR /app

# 3. Copy and install dependencies first (maximizes Docker build cache!)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy application source code & create non-root user
COPY . .
RUN adduser -D appuser
USER appuser

# 5. Document port & define runtime command
ENV FLASK_ENV=production
EXPOSE 5000
CMD ["python", "app.py"]
```
**Automated Build & Run Commands:**
```bash
docker build -t flask-api:1.0 .          # Builds image automatically from Dockerfile
docker run -d -p 5000:5000 flask-api:1.0 # Launches containerized app
```

### 5. Advantages & Best Practices
- **Advantages:** Deterministic builds, rapid CI/CD integration, version-controlled dependencies, and effortless image sharing via Docker Hub.
- **Best Practices:** Always include a `.dockerignore` file (excluding `.git`, `node_modules`, `__pycache__`), copy dependency manifests before source code for layer caching, and use **multi-stage builds** + non-root `USER` for small secure images.

### 6. Exam Memory Hook
- **`Dockerfile` = Declarative script ("source code" of a Docker image) executed top-to-bottom**.
- **Must-know 7 Instructions:** `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV`, `EXPOSE`, `CMD` (plus `USER` for security).
- **Build-Time vs Runtime:** **`RUN`** executes while *building* the image; **`CMD`/`ENTRYPOINT`** execute when *starting* the container.""",
        "examTip": "Include a clean, well-ordered `Dockerfile` (showing `COPY requirements.txt` before `COPY . .` for layer caching) and contrast build-time `RUN` vs startup `CMD`.",
    },
    {
        "id": "devops-22",
        "unitNumber": 10,
        "topics": ["Docker Compose Multi-Container Apps"],
        "coreRelevance": 11,
        "primaryQuestion": "How do you create a Docker Compose file to define and run a multi-container web application? Explain the key elements used in the file.",
        "sources": [("Summer 2026", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker Compose** is a declarative orchestration tool for defining, linking, and running **multi-container Docker applications** on a host using a single YAML configuration file (`docker-compose.yml`). Instead of issuing separate `docker run`, `docker network`, and `docker volume` commands for every tier (web app, API, cache, database), Compose manages the entire stack as one cohesive application with one command (`docker compose up -d`).

### 2. Detailed Explanation of Creating & Running a Multi-Container Stack

#### Key Elements Inside `docker-compose.yml`
1. **`services:` (Core Containers):** Top-level block declaring each container service (e.g., `web`, `db`, `redis`).
2. **`build:` / `image:`:** Tells Compose either to build a custom local service from a `Dockerfile` (`build: ./web`) or pull a pre-built registry image (`image: postgres:16-alpine`).
3. **`ports:`:** Publishes container ports to the host machine using `"hostPort:containerPort"` syntax (e.g., `"8000:8000"`).
4. **`environment:` / `env_file:`:** Injects runtime configuration (DB credentials, `DB_HOST=db`, `NODE_ENV=production`) cleanly without hardcoding inside images.
5. **`depends_on:`:** Controls startup order so backend databases start before web/API containers attempt connections (can be combined with `healthcheck` conditions).
6. **`volumes:`:** Mounts persistent **named volumes** (`pg_data:/var/lib/postgresql/data`) so database state survives container restarts, or bind mounts for live code development.
7. **`networks:`:** Attaches services to an isolated virtual bridge network where Compose's built-in DNS lets containers communicate directly using **service names as hostnames** (`http://web`, `postgres://db:5432`).

### 3. Visual Architecture & Complete Multi-Container `docker-compose.yml`

```text
+-------------------------------------------------------------------+
|                   Compose Network: app-network                    |
|                                                                   |
|  [Host :8000] --> [web (Django/Node)] --hostname:"db"--> [db]     |
|                                                            |      |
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

### 4. Step-by-Step Lifecycle Commands
```bash
# 1. Build images, create network/volumes, and start all containers detached
docker compose up -d --build

# 2. Verify running containers and check live logs
docker compose ps
docker compose logs -f web

# 3. Execute maintenance command inside a running service
docker compose exec web python manage.py migrate

# 4. Stop and remove containers + network cleanly (preserves pg_data volume!)
docker compose down
```

### 5. Advantages & Use Cases
- **Advantages:** Single-file declarative configuration, instant team onboarding (`docker compose up`), automatic DNS service discovery, environment isolation, and trivial horizontal scaling (`--scale`).
- **Use Cases:** Local full-stack development (Frontend + API + DB + Redis), automated CI integration testing, and single-server staging deployments.

### 6. Exam Memory Hook
- **7 Essential YAML Elements:** `services`, `build`/`image`, `ports`, `environment`, `depends_on`, `volumes`, `networks`.
- **Service Linking:** Containers talk via **service names** (`DB_HOST=db`) over Compose's private bridge network.
- **Commands:** `docker compose up -d --build`, `ps`, `logs`, `exec`, `down`.""",
        "examTip": "Include a clean multi-service `docker-compose.yml` using **every major key** (`build`, `image`, `ports`, `environment`, `depends_on`, named `volumes`, `networks`) plus lifecycle commands.",
    },
    {
        "id": "devops-23",
        "unitNumber": 15,
        "topics": ["Capstone Pipeline Security Plan", "End-to-End Integration"],
        "coreRelevance": 9,
        "primaryQuestion": "Design a plan for integrating DevOps security measures into a capstone project pipeline, including authentication, access control, and vulnerability scanning tools.",
        "sources": [("Summer 2026", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
Integrating **DevOps security measures (DevSecOps)** into a **capstone project CI/CD pipeline** ensures that code, third-party dependencies, container images, secrets, and runtime Kubernetes deployments are automatically authenticated, authorized, and scanned for vulnerabilities at every stage—delivering rapid feature releases without sacrificing production security.

### 2. Detailed Security Integration Plan (Across 4 Pipeline Phases)

#### Phase 1: Authentication, Identity & Access Control (SCM & CI/CD)
1. **Multi-Factor Authentication (MFA) & Short-Lived Tokens:** Enforce mandatory MFA/2FA for all developers on GitHub, Jenkins, Docker Hub, and cloud consoles. Replace static long-lived API keys with **SSH keys** and **OIDC short-lived tokens** for CI-to-cloud deployments.
2. **Branch Protection & Least-Privilege RBAC:** Lock the `main` branch (require signed commits, >=1 peer Pull Request review, and passing CI security gates). Configure **Role-Based Access Control (RBAC)** so CI runners and Kubernetes service accounts receive *only* minimum permissions required for their namespace.

#### Phase 2: Pre-Commit & CI Code/Secret Scanning
3. **Secret Leakage Prevention (`Gitleaks` / `TruffleHog`):** Run automated secret scanning as a pre-commit hook and CI step to block accidental commits of `.env` files, database passwords, or AWS credentials.
4. **Static Analysis (SAST) & Dependency Auditing (SCA):** Run **SonarQube / Semgrep** (SAST) for code flaws (SQL injection, XSS) alongside **`npm audit` / `pip-audit` / Snyk / Dependabot** (SCA) to detect vulnerable third-party libraries.

#### Phase 3: Container Hardening, Vulnerability Scanning & Signing
5. **Minimal Non-Root Container Images:** Write multi-stage `Dockerfile`s based on `alpine`/`distroless` switching to a non-root `USER appuser`.
6. **Container CVE Gate (`Trivy` / `Docker Scout`) & Image Signing (`Cosign`):** Automatically fail the pipeline if any `HIGH` or `CRITICAL` CVE is detected, then cryptographically sign passing images with **Sigstore Cosign** before pushing to a private registry.

#### Phase 4: Secure Deployment, Runtime Secrets & Audit Monitoring
7. **Externalized Runtime Secrets & K8s Hardening:** Inject runtime credentials securely via **HashiCorp Vault** or encrypted **Kubernetes Secrets**, enforce **OPA / Kyverno Policy-as-Code** admission checks, isolate database pods with **NetworkPolicies**, and stream audit/runtime alerts to **Prometheus + ELK**.

### 3. Visual End-to-End Secure Capstone Architecture & Tool Matrix

```text
[1. SCM & Auth] --------> [2. CI Code & Secrets] -----> [3. Container Security] -----> [4. Runtime & Audit]
• MFA + Branch Protect    • Gitleaks Secret Scan        • Non-root Multi-Stage       • HashiCorp Vault Secrets
• OIDC + K8s RBAC         • SonarQube (SAST)            • Trivy CVE Scan Gate        • NetworkPolicies + OPA
                          • Snyk / Dependabot (SCA)     • Sigstore Cosign Sign       • Prometheus + ELK Alerts
```

| Security Area | Specific Control Implemented | Tool / Mechanism |
|---|---|---|
| **Authentication** | Enforce 2FA/MFA + passwordless OIDC | GitHub MFA, OIDC Tokens, SSH Keys |
| **Access Control** | Protected `main` + Least-privilege namespace roles | GitHub Branch Protection, **Kubernetes RBAC** |
| **Secret Security** | Pre-commit leak block + dynamic runtime injection | **Gitleaks**, **HashiCorp Vault** |
| **Code & Dependency Scan** | Automated SAST & SCA checks on every PR | **SonarQube**, **Semgrep**, **Snyk / Dependabot** |
| **Container & Runtime** | CVE build gate + image signing + policy guardrails | **Trivy**, **Sigstore Cosign**, **OPA / Kyverno** |

### 4. Practical Capstone Pipeline Implementation (`GitHub Actions` Snippet)
```yaml
name: Secure Capstone CI-CD
on: [pull_request, push]

jobs:
  security-and-build:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write       # Short-lived OIDC authentication
    steps:
      - uses: actions/checkout@v4
      - name: Scan for Hardcoded Secrets
        uses: gitleaks/gitleaks-action@v2
      - name: Run SAST & Dependency Audit
        run: npx snyk test --severity-threshold=high
      - name: Build Non-Root Container Image
        run: docker build -t ghcr.io/capstone/api:${{ github.sha }} .
      - name: Trivy Container CVE Gate
        run: trivy image --exit-code 1 --severity CRITICAL ghcr.io/capstone/api:${{ github.sha }}
```

### 5. Operational Benefits & Trade-offs
- **Benefits:** Prevents credential leaks, stops vulnerable libraries and containers from reaching users, enforces consistent compliance policies automatically, and builds production-grade DevSecOps readiness.
- **Trade-off:** Requires calibrating scan severity gates (`CRITICAL`/`HIGH`) initially so urgent bug fixes aren't stalled by low-risk informational warnings.

### 6. Exam Memory Hook
- Structure your plan into **4 sequential phases**: **Auth/RBAC → Code/Secrets Scan → Container Scan/Sign → Runtime Secrets/Monitoring**.
- Memorize exact tool pairings: **Auth/RBAC** (`MFA`, `OIDC`, `K8s RBAC`), **Secrets** (`Gitleaks`, `Vault`), **Code/Deps** (`SonarQube`, `Snyk`), **Containers** (`Trivy`, `Cosign`), **Policy/Logs** (`OPA`, `Prometheus+ELK`).""",
        "examTip": "Present a clear **4-phase blueprint** explicitly naming tools for **Authentication/RBAC**, **Secret/Code Scanning**, **Container Scanning/Signing**, and **Runtime/Audit Monitoring**.",
    },
]
