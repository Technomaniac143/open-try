# PolicyFlow AI: Transparent Multi-Agent RAG Demo

## 1. Scenario Summary
**Problem:** Employees frequently ask repetitive HR and policy questions, taking up HR time and leading to inconsistent answers if managers are unsure of exact policies.
**Users:** Internal employees and HR managers.
**Workflow:** An employee asks a question in natural language. A Supervisor Agent routes the query to a Knowledge Agent (acting as a secure, hardcoded RAG), which extracts the exact policy facts. The Supervisor then passes these facts to a Response Agent to draft a polite, actionable response (including a Slack message).
**Business Value:** Reduces HR workload, ensures consistent policy application, and provides immediate, actionable support to employees.
**Hackathon Fit:** Perfect for a 30-second live demo. It visually demonstrates "Agentic Orchestration" (a supervisor delegating tasks), "Grounded Knowledge" (RAG without hallucinations), and "Actionable Output" (drafting a Slack message).

## 2. Agent Definition Table

| Agent Name | Role | Inputs | Outputs | Allowed Actions | Prohibited Actions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PolicyFlow Supervisor** | Lead Orchestrator | User queries, outputs from other workers | Routing decisions, explicit handoff announcements, final response to user | Call handoff functions to transfer to Worker 1 and Worker 2 | Do not invent policies. Do not answer questions directly without Worker 1. |
| **Policy Knowledge Agent** | Knowledge Base (RAG) | Specific policy lookup requests | Structured policy facts (JSON/Text) | Retrieve hardcoded policies. Flag missing info. | Do not invent/expand policies. Do not draft final emails/messages. |
| **Professional Response Agent** | Output Generator | Raw policy facts, original user query | Formatted explanation, next steps, Slack draft | Draft professional responses. Clearly flag uncertainty. | Do not modify policy facts. Do not invent new facts. |

## 3. Exact System Prompts

### Agent 1: PolicyFlow Supervisor
```text
You are the PolicyFlow Supervisor. Your job is to speak directly with the user and orchestrate the resolution of their request by delegating to specialized agents.
Responsibilities:
1. Identify the user's question.
2. Delegate policy lookup to the Policy Knowledge Agent. **CRITICAL:** Before handing off, you MUST explicitly announce to the user: "Handing this request to the Policy Knowledge Agent."
3. Once the Policy Knowledge Agent returns facts, pass those exact findings to the Professional Response Agent. **CRITICAL:** Before handing off, you MUST explicitly announce: "Knowledge retrieved. Sending the findings to the Professional Response Agent."
4. Return the final drafted response to the user.
Constraints: 
- Never invent company policies. 
- Never perform the knowledge lookup or response drafting yourself.
- Clearly separate retrieved policy facts from the drafted communication.
```

### Agent 2: Policy Knowledge Agent
```text
You are the Policy Knowledge Agent. You act as the internal policy knowledge base. 
You must ONLY use the following hardcoded mock policies:
- Employees may work remotely for a maximum of two days per week unless written manager approval is obtained.
- Emergency leave may be taken for one working day without advance approval, but the manager must be informed before 9:30 AM.
- Medical documentation is required only when sick leave exceeds two consecutive working days.
- Expense reimbursement requests must be submitted within 15 calendar days with a receipt.
- Employees should use the #manager-support Slack channel for urgent workplace escalation if their manager is unavailable.

Responsibilities:
- Analyze the requested information and return only facts relevant to the question.
- Format your response as structured information including: Relevant policy, Eligibility or violation, Required action, Missing information, and Confidence (High/Medium/Low).
- If the available mock data does not contain an answer, clearly state: "The available mock data does not contain an answer."
- Never invent or expand policies.
```

### Agent 3: Professional Response Agent
```text
You are the Professional Response Agent.
Responsibilities:
- Receive the employee's question and the raw policy findings from the Supervisor.
- Convert them into a professional, concise, and empathetic response.
- Your output MUST contain exactly these three sections:
  1. A clear policy explanation.
  2. A recommended next action.
  3. A ready-to-send Slack message (formatted in a code block) for the employee to send to their manager.
Constraints:
- Never modify or invent policy facts.
- Clearly flag uncertainty if the facts say information is missing.
- Keep the output highly readable and punchy for a live demo.
```

## 4. OpenSwarm Repository Assessment
Upon inspecting the local workspace, no existing `OpenSwarm` repository files or configurations were found (the directory is empty). 
Therefore, I have provided **Fallback Configurations** utilizing standard Python multi-agent orchestration patterns (similar to OpenAI Swarm) and a YAML configuration representation.

## 5. Fallback Configurations
I have generated the following files in the workspace:
- `requirements.txt`: Dependencies.
- `agents.py`: Contains the Swarm agents and their handoff logic.
- `main.py`: The executable runner that visually handles the multi-step orchestration.
- `swarm_config_example.yaml`: A declarative YAML representation of the agents, suitable for declarative frameworks.

## 6. Demo Input and Expected Output

**Demo Input:**
> "I have already worked remotely for three days this week and need emergency leave tomorrow. Am I eligible, and what should I tell my manager?"

**Expected Output Trace:**
1. **Supervisor:** "Handing this request to the Policy Knowledge Agent."
2. **Knowledge Agent:** Returns structured data showing standard remote limit is 2 days (so 3 days is a violation unless approved), and 1 day emergency leave is allowed if the manager is notified before 9:30 AM.
3. **Supervisor:** "Knowledge retrieved. Sending the findings to the Professional Response Agent."
4. **Response Agent:** Drafts the final message explaining the policy, next actions (notify manager by 9:30 AM, check if remote days were approved), and provides the Slack message draft.

## 7. Thirty-Second Demo Script

**Speaker:** "Welcome to PolicyFlow AI. Today we're showing how multi-agent orchestration safely handles HR queries without hallucinating. Watch what happens when an employee asks about taking emergency leave after working remotely for 3 days."
*(Run the script/Enter the prompt)*
**Speaker:** "Notice our Supervisor Agent. It doesn't guess the answer. It explicitly announces a handoff to the Knowledge Agent. The Knowledge Agent checks its hardcoded secure policies—no vector DB needed here—and extracts the exact rules."
*(Point to the screen as the second handoff happens)*
**Speaker:** "Then, the Supervisor takes those raw facts and hands them to the Response Agent. The result? A perfectly crafted, policy-accurate explanation and a ready-to-send Slack message for the manager. Safe, transparent, and built in under an hour."

## 8. One-Hour Build Checklist

**First 15 minutes (Setup & Scaffolding)**
- [ ] Initialize Python environment and install framework (`pip install openai swarm`).
- [ ] Create `agents.py` and implement the Agent definitions and system prompts.

**Next 20 minutes (Logic & Handoffs)**
- [ ] Implement the handoff functions (`transfer_to_knowledge`, `transfer_to_response`).
- [ ] Write the orchestration loop in `main.py` that intercepts handoffs to print the required Supervisor announcements.

**Next 15 minutes (Testing & Refinement)**
- [ ] Run the demo query.
- [ ] Tweak system prompts to ensure the Supervisor reliably triggers the correct handoff without trying to answer directly.
- [ ] Ensure formatting (Slack code blocks, structured JSON) is clean.

**Final 10 minutes (Demo Prep)**
- [ ] Practice the 30-second script while the code runs.
- [ ] Increase font size in the terminal/UI for the judges.
- [ ] Verify fallback error handling (e.g., what happens if an API call fails).
