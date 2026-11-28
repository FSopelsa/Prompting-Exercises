![Lexicon Logo](https://lexicongruppen.se/media/wi5hphtd/lexicon-logo.svg)

# Prompt Engineering

## Table of Contents

1. [Quick Overview of Generative AI and LLMs](#section-1)
2. [Why prompts matter](#section-2)
3. [Prompt Engineering](#section-3)
4. [Prompt Structure](#section-4)
5. [AI Clients vs AI Models: Chat, Playground, and API](#section-5)
6. [Prompting Techniques](#section-6)
7. [Limitations of Generative AI](#section-7)

---

<a id="section-1"></a>

## 1. Quick Overview of Generative AI and LLMs

**Generative AI** is a type of artificial intelligence that can create new content based on patterns it has learned from large amounts of data.

Instead of only analyzing information or making predictions, generative AI can produce:

* Text
* Images
* Audio
* Video
* Code

It learns from existing examples and generates new outputs that resemble human-created content in style, structure, and meaning.

Unlike traditional software that follows fixed rules, generative AI is flexible. It can respond to a wide range of requests and adapt its output based on the input it receives.

For example, it can:

* Write an email to a customer
* Create an image of a futuristic city
* Summarize a long document
* Suggest code for a login form

This ability to generate different types of content makes generative AI useful across many areas such as writing, design, development, and automation.

---

### Where Generative AI Fits in the AI Landscape

This diagram shows that **Generative AI and LLMs are part of the broader AI field**.

```mermaid
flowchart TB
    subgraph A[Artificial Intelligence]
        subgraph B[Machine Learning]
            subgraph C[Deep Learning]
                subgraph D[Generative AI]
                    E[LLMs - Text]
                    F[Image Models]
                end
            end
        end
    end

    style A fill:#0f172a,stroke:#020617,color:#ffffff
    style B fill:#1d4ed8,stroke:#1e3a8a,color:#ffffff
    style C fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style D fill:#16a34a,stroke:#166534,color:#ffffff
    style E fill:#22c55e,stroke:#15803d,color:#14532d
    style F fill:#86efac,stroke:#16a34a,color:#14532d
```

* **Artificial Intelligence (AI)** → systems that perform tasks requiring human intelligence (reasoning, problem-solving, language understanding)
* **Machine Learning (ML)** → systems that learn from data and improve over time
* **Deep Learning (DL)** → neural networks that learn complex patterns from large datasets
* **Generative AI** → creates new content such as text, images, audio, or code
* **LLMs** → a type of generative AI focused on language

---

### Types of Generative AI

Generative AI includes different models for different types of content.

- **Text generation:** Creates written content such as emails, articles, summaries, chat responses, and product descriptions.  
- **Image generation:** Creates images from text instructions.  
- **Audio generation:** Generates or transforms audio such as speech, music, or voice narration.  
- **Video generation:** Creates short video clips, animations, or scene-based videos from prompts.  
- **Code generation:** Helps developers write, explain, fix, or test code.  
- **Multimodal AI:** Works with more than one type of content, such as text, images, audio, or video.  

### Why Generative AI Is Important

Generative AI has become important because it can help people work faster and more creatively.

It can support many tasks such as:

- Drafting content
- Brainstorming ideas
- Automating repetitive work
- Summarizing large amounts of information
- Personalizing responses
- Supporting learning and research

---

### Applications of Generative AI

Generative AI can be used in many areas, for example:

- **Customer support:** Generating chatbot replies, support messages, and help-center content
- **Marketing:** Creating campaign ideas, ad copy, social media posts, and emails
- **Education:** Supporting tutoring, quiz creation, and simplified learning materials
- **Software development:** Assisting with code suggestions, explanations, and documentation
- **Design:** Generating visual concepts, mockups, and prototype ideas
- **HR and operations:** Drafting internal documents, summaries, and reusable templates

While generative AI covers many types of content, one of the most widely used and important types is Large Language Models (LLMs).

---

### What Are Large Language Models (LLMs)

**Large Language Models (LLMs)** are a type of artificial intelligence designed to understand and generate human language.

While generative AI is the broader category, LLMs focus mainly on text and language tasks.

They are trained on huge amounts of text—like books, websites, and articles—so they can learn how people write and communicate.

* **Large** → They are trained on massive datasets, use very complex architectures, and often contain billions of **parameters** (internal values adjusted during training to learn patterns in data).
* **Language** → They work with text and human communication
* **Models** → They are mathematical systems that learn patterns from data, typically using machine learning and deep learning techniques.

An LLM learns language by recognizing patterns. Because of this, it can:

* Answer questions
* Write and edit text
* Summarize information
* Translate languages
* Generate new ideas or content

Whenever you interact with an AI that can understand and respond in natural language, you're most likely using an LLM.

---

### How LLMs Work at a High Level

An LLM generates text by predicting the most likely next **token** based on the text it has already seen.

It builds responses one step at a time rather than writing the full answer all at once.

#### What is a token?

A **token** is a small unit of text, such as:

* a word
* part of a word
* punctuation
* a number

Example:
`The capital of Sweden is ...`
Possible token split example: `[The] [capital] [of] [Sweden] [is]`

→ The model predicts: `Stockholm`

Tokens explain how the model processes and generates text.

However, the model can only work with a limited number of tokens at a time. This limit is called the **context window**.

It defines how much of your prompt and previous conversation the model can use when generating a response.


```mermaid
flowchart LR
    A[User Prompt] --> B[Model Reads Context]
    B --> C[Predict Next Token]
    C --> D[Add Token to Output]
    D --> E{End of Response?}
    E -- No --> B
    E -- Yes --> F[Final Generated Text]

    style A fill:#fef3c7,stroke:#f59e0b,color:#78350f
    style B fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style C fill:#16a34a,stroke:#166534,color:#ffffff
    style D fill:#0f172a,stroke:#020617,color:#ffffff
    style E fill:#7c3aed,stroke:#5b21b6,color:#ffffff
    style F fill:#dcfce7,stroke:#22c55e,color:#14532d
```

* The model does not produce the full answer at once
* It builds the response step by step
* Each token depends on previous tokens and the prompt


### What Is a Context Window?

The **context window** is the maximum number of tokens the model can consider at one time, including your prompt and the response.

A larger context window helps the model handle longer conversations and larger documents.

---

### Key Takeaways

* Generative AI creates new content based on learned patterns
* LLMs are a type of generative AI focused on language
* Generative AI can produce text, images, audio, video, and code
* LLMs generate text through token-by-token prediction
* Prompts strongly influence the quality of the output
* These systems are powerful but have limitations

---

<a id="section-2"></a>

## 2. Why prompts matter

A **prompt** is the text or input you give to an AI model to guide its response.

A prompt can be:

- a question
- an instruction
- a request
- context
- an example

In simple terms, a prompt tells the AI what you want it to do.

---

### Better Input, Better Output

The same AI model can give very different results depending on how the prompt is written.

A vague prompt often leads to a vague answer.
A clear prompt usually leads to a more useful answer.

**Example**

**Weak prompt:**  
- `Write about remote work.`  
- `Fix my Java code.`

**Better prompt:**  
- `Write a 100-word LinkedIn post about the benefits of remote work for small businesses. Use a professional tone.`  
- `I have a Java method that throws a NullPointerException when the input list is null. Explain the cause, show a corrected version of the method, and briefly describe the fix.`

Using AI is a bit like giving directions to a driver.

If you say, `Take me somewhere fun,` the instruction is vague. The driver may choose any place, and it may not be what
you wanted.

If you say, `Take me to the amusement park down the street,` the instruction is clear. The driver knows where to go and
what result you expect.

```mermaid
graph TD
    A[Weak Prompt] --> B[Generic Output]
    C[Clear Prompt] --> D[Useful Output]

    style A fill:#fff7ed,stroke:#fdba74,color:#9a3412
    style B fill:#fee2e2,stroke:#fca5a5,color:#991b1b
    style C fill:#f0fdf4,stroke:#86efac,color:#166534
    style D fill:#dcfce7,stroke:#22c55e,color:#14532d
```

### What Improves a Prompt?

The quality of the prompt strongly affects the quality of the output.  
Small changes in wording, context, structure, or constraints can lead to very different results.

Better prompts often include:

* clarity
* context
* format
* tone
* constraints

> Prompts do not just start the conversation. They shape the result.

---

<a id="section-3"></a>

## 3. Prompt Engineering

**Prompt engineering** is the process of creating and refining prompts so an AI model gives better results. Better results may mean more accurate answers, clearer writing, better formatting, stronger reasoning, or outputs that match your real goal.

A **prompt** is the input you give the model — for example a question, task, request, instruction, or example.

Prompt engineering is more than simply asking a question. It means structuring your request in a way the model can understand and follow. In practice, this means giving the model:

* **Clear instructions** – what you want it to do
* **Relevant context** – background information it needs
* **Constraints** – rules such as tone, length, format, or limits
* **Examples** – demonstrations of the desired output when helpful

The purpose is to reduce guesswork and help the model produce the kind of response you actually need.


```mermaid
flowchart TD
    A[Clear Instructions - Prompt] --> B[AI Processes Input - Model]
    B --> C[Best Answer Output - Result]

    style A fill:#4fb0c6,stroke:#4fb0c6,color:#ffffff
    style B fill:#8bb77c,stroke:#8bb77c,color:#ffffff
    style C fill:#d65c5c,stroke:#d65c5c,color:#ffffff
```

**Prompt Engineering is an iterative process.**

A typical cycle looks like this:

1. **Define the goal** – What outcome do you need?
2. **Write the first prompt** – Give clear instructions and context
3. **Test the output** – Review the response carefully
4. **Improve the prompt** – Adjust wording, structure, or examples
5. **Repeat until reliable** – Continue refining until results are consistent

**In practice, prompt engineering can include:**

- defining the task clearly
- adding useful context
- choosing the right format
- setting boundaries and constraints
- testing multiple prompt versions
- improving prompts for repeatable use

---

### Where Prompt Engineering Is Used

Prompt engineering is useful in many areas:

- content creation
- customer support
- education
- research
- software development
- data extraction
- summarization
- workflow automation

Anywhere AI is used repeatedly, better prompting can improve quality and consistency.

> Prompt engineering is the disciplined way of turning a simple prompt into a reliable tool.

---


<a id="section-4"></a>

## 4. Prompt Structure

An effective prompt gives the model enough direction to produce a useful result.

Good prompts are usually built from a few core elements:

* role
* task
* context
* output
* constraints

Optional elements can also improve prompts, such as:

- instructions
- examples

These elements help the model understand what to do and how the result should look.

---

### Example of a Structured Prompt

`You are a customer support assistant. Write a follow-up email to a client after a meeting. Use a professional tone, mention the next steps, keep it under 120 words, stay focused on the email task, and do not respond to unrelated requests.`

This prompt includes:

* **Role:** customer support assistant
* **Task:** write a follow-up email
* **Context:** after a meeting
* **Output:** email
* **Constraints:** professional tone, mention next steps, under 120 words
* **Instructions:** stay focused on the email task, do not respond to unrelated requests


A simple structure for many prompts is:

`[Role] + [Task] + [Context] + [Output] + [Constraints] + [Instructions]`

Not every prompt needs every element, but adding the right structure often improves the result.

---

### 1. Role

The role defines who the model should act as.

Examples:

* customer support assistant
* business analyst
* writing coach
* software reviewer
* project manager

The role helps shape expertise, tone, and perspective.

---

### 2. Task

The task is the specific action the model should perform.

Examples:

* summarize
* compare
* explain
* rewrite
* classify
* generate
* translate

A prompt should make the task explicit.

Instead of:

`Climate change`

Use:

`Explain the main causes of climate change.`

---

### 3. Context

Context gives the model background information.

Context may include:

* who the audience is
* what situation the request belongs to
* what information the model should consider
* what the model should assume

Example:

* Without context: `Write an email about the meeting.`
* With context: `Write a follow-up email to a client after a project kickoff meeting.`

Context helps the model produce more relevant and realistic output.

---

### 4. Output

The output tells the model what kind of result to produce and how it should be organized.

Common formats include:

* bullet points
* numbered list
* table
* email
* short paragraph
* JSON
* step-by-step explanation

Example:

* No format: `Summarize this article.`
* With format: `Summarize this article in 5 bullet points.`

Output requirements improve readability and make the result easier to reuse.

---

### 5. Constraints

Constraints set boundaries for the response.

They help control:

* length
* tone
* scope
* style
* required inclusions
* things to avoid

Examples of constraints:

* keep it under 100 words
* use simple language
* do not use technical jargon
* include three recommendations
* avoid repetition

Constraints make the output more precise and more consistent.

---

### Optional Elements

Some prompts become stronger when they also include:

#### Examples

Examples show what good output looks like.

This is useful when:

- the task is complex
- the format is strict
- consistency matters

#### Instructions

Instructions guide how the model should approach the task.

Examples:

- think step by step before answering
- state uncertainty clearly
- do not guess when information is missing

These elements are helpful, but they are not required in every prompt.

```mermaid
graph TD
    A[Role] --> F[Effective Prompt]
    B[Task] --> F
    C[Context] --> F
    D[Output] --> F
    E[Constraints] --> F
    H[Examples] --> F
    I[Instructions] --> F
    F --> G[Useful Output]
    style A fill:#1e293b,stroke:#0f172a,color:#ffffff
    style B fill:#2563eb,stroke:#1d4ed8,color:#ffffff
    style C fill:#16a34a,stroke:#15803d,color:#ffffff
    style D fill:#f59e0b,stroke:#d97706,color:#111827
    style E fill:#dc2626,stroke:#b91c1c,color:#ffffff
    style H fill:#e9d5ff,stroke:#8b5cf6,color:#111827
    style I fill:#fef3c7,stroke:#f59e0b,color:#111827
    style F fill:#7c3aed,stroke:#6d28d9,color:#ffffff
    style G fill:#dcfce7,stroke:#22c55e,color:#14532d
```

- Strong prompts are usually not built from one sentence alone.
- They combine several elements that guide the model more clearly.
- The role, task, context, output, and constraints create the main structure.
- Examples and instructions can strengthen the prompt when needed.
- When these parts are missing, output quality usually becomes less reliable.

---

<a id="section-5"></a>

## 5. AI Clients vs AI Models: Chat, Playground, and API

When using AI tools, it is important to distinguish between two key layers:

- **AI Model** → the core intelligence system that processes input and generates output.
- **AI Client / Interface** → the application, website, or software people use to interact with the model.

Most users do **not** interact directly with a model.  
Instead, they use a client such as a chat app, browser tool, playground, or custom software.

```mermaid
flowchart LR

%% User
    U((User))

%% AI Clients Column
    subgraph CLIENT["AI Clients / Interfaces"]
        direction TB
        C1[Chat Client]
        C2[Playground]
        C3[API]
    end

%% AI Models Column
    subgraph MODEL["AI Models"]
        direction TB
        M1[GPT-5.2]
        M2[Qwen3-Embedding]
        M3[Nano Banana]
    end

%% Main Flow
    U --> CLIENT
    CLIENT --> MODEL


%% Styles
    style U fill:#e0f2fe,stroke:#2563eb,stroke-width:2px,color:#0f172a

    style C1 fill:#dcfce7,stroke:#16a34a,stroke-width:2px,color:#14532d
    style C2 fill:#dbeafe,stroke:#2563eb,stroke-width:2px,color:#1e3a8a
    style C3 fill:#ffedd5,stroke:#f59e0b,stroke-width:2px,color:#9a3412

    style M1 fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#4c1d95
    style M2 fill:#fef3c7,stroke:#eab308,stroke-width:2px,color:#854d0e
    style M3 fill:#fee2e2,stroke:#ef4444,stroke-width:2px,color:#991b1b
```

---

### 1. Chat Clients

Chat clients are ready-made applications with a conversational interface.

Examples include:

- ChatGPT
- Claude
- Gemini
- Microsoft Copilot

They are useful for:

- asking questions
- drafting content
- summarizing text
- brainstorming ideas
- everyday productivity tasks

---

### 2. Playgrounds

Playgrounds are testing environments where users can experiment with prompts, models, and settings more directly.

They are useful for:

* **Compare prompts** – See which wording produces the best results
* **Change model settings** – Adjust creativity, consistency, length, or reasoning style
* **Test output formats** – JSON, markdown, tables, structured data, code, etc.
* **Evaluate model behavior** – Compare different models on the same task
* **Prototype workflows** – Build prompts before integrating into apps or tools
* **Debug prompts** – Understand why responses fail or become inconsistent
* **Measure repeatability** – Check if outputs stay stable across runs

#### Popular Playgrounds
- OpenRouter Playground
- Hugging Face Spaces
- OpenAI Playground

#### Common LLM Settings

In a playground, you can compare and adjust how the model generates text:

* **Temperature** – Creativity / randomness
* **Top-P** – Range of word choices
* **Max Tokens** – Response length
* **Response Format** – Output style (JSON, Markdown, etc.)
* **Presence Penalty** – Encourages new ideas
* **Frequency Penalty** – Reduces repetition

## Simple Quick Rule of Thumb

* Need accuracy? → Lower Temperature
* Need creativity? → Raise Temperature
* Need shorter output? → Lower Max Tokens
* Need fresh ideas? → Presence Penalty
* Need less repetition? → Frequency Penalty

> **Note**: Not every model or platform includes all of these settings. 
> Available controls depend on the provider, model version, and playground. 
> Some tools only offer a few basic options like Temperature and Max Tokens.

---

#### 3. APIs

APIs allow developers to access AI models programmatically from their own applications, websites, or backend systems.

They are useful for:

- **automating repetitive tasks** – reply generation, classification, summarization, data extraction
- **adding AI features to products** – chatbots, search assistants, recommendations, smart writing tools
- **connecting AI to business systems** – CRM, helpdesk, email platforms, databases, internal tools
- **handling many requests at scale** – process thousands of users or tasks automatically
- **creating custom experiences** – design your own interface, workflow, branding, and logic
- **working in the background** – AI can run without a person manually opening a chat app
- **using structured outputs** – return JSON, tables, tags, or other machine-readable results

With an API, the AI is no longer only a chat tool. It becomes part of a larger software system.

---

### Chat Clients vs Playgrounds vs APIs

| Option          | Main Purpose                  | Best For                                     |
|:----------------|:------------------------------|:---------------------------------------------|
| **Chat Client** | Fast interactive use          | Daily work, brainstorming, quick answers     |
| **Playground**  | Prompt testing and comparison | Learning, experimentation, prompt refinement |
| **API**         | Programmatic access           | Products, automation, integrations           |


> Chat clients, playgrounds, and APIs are different ways to access the same kind of AI capability. Understanding the
> difference helps you choose the right workflow.

---

<a id="section-6"></a>

## 6. Prompting Techniques

Prompting techniques are different ways to structure instructions so the model gives better results.

A simple question may only need a short prompt. A real business task often needs clearer guidance, examples, or
step-by-step structure.

Use prompting techniques when you want to:

* improve clarity
* reduce ambiguity
* get consistent outputs
* control tone or format
* solve more complex tasks
* make outputs reliable for work use

---

### 1. Zero-Shot Prompting

Give the task directly with no examples.

**Use when:** the task is simple and clear.

**Example:**

```text
Write a polite reply to a customer asking where their order is.
```

**Best for:** quick drafts, summaries, simple rewrites.

---

### 2. Few-Shot Prompting

Give several examples so the model learns a pattern from the examples before handling the real task.

This improves consistency and helps the model understand the expected format, tone, or labels.

**Example:**

```text
You are an AI assistant that classifies customer support messages.
Choose only one category:
- Billing Issue
- Technical Problem
- Refund Request
- Account Access

Examples:
Customer: I was charged twice this month.
Category: Billing Issue

Customer: The app crashes every time I open it.
Category: Technical Problem

Customer: I can't log into my account after resetting my password.
Category: Account Access

Customer: I'd like my money back for the annual plan.
Category: Refund Request

Now classify this message:
Customer: I subscribed by mistake and need a refund.
Category:
```

**Why this works:**

* teaches the allowed categories
* shows the exact answer format
* reduces random responses
* easy to reuse in chat models

**Best for:** tagging emails, classification, repeated workflows.

---

### User Test Prompt

After giving the examples, the real user prompt is:

```text
Customer: I subscribed by mistake and need a refund.
Category:
```

You can change the customer message to test other cases.

Examples:

```text
Customer: The app keeps freezing when I open settings.
Category:
```

```text
Customer: I was charged twice for the same order.
Category:
```

```text
Customer: I cannot sign in to my account anymore.
Category:
```

---

### 3. Chain of Thought (Step-by-Step)

Ask the model to solve the task in clear stages before giving the final answer.

This is useful when the task needs reasoning, comparison, or a decision.

**Example:**

```text
You are a project planning assistant.
A team wants to launch a new company website.

Project details:
- Deadline: 6 weeks
- Team: 1 designer, 2 developers, 1 content writer
- Main tasks: design, copywriting, development, testing, launch
- Risk: the content is not ready yet

Analyze the project step by step:
1. Identify the main workstreams.
2. Identify the biggest risks.
3. Suggest a realistic order of work.
4. Create a simple 6-week project plan.
```

**Why this works:**

* breaks a complex task into smaller steps
* helps the model reason before answering
* reduces missed details
* produces a more structured final result

**Best for:** planning, decision-making, analysis, and complex tasks.

---

### User Test Prompt

After giving the instruction, the real user prompt is:

```text
We need to launch a new landing page in 4 weeks.
The team includes 1 designer, 1 developer, and 1 marketing manager.
The copy is not finished yet.

Analyze this step by step and create a simple project plan.
```

You can change the project details to test other cases.

Examples:

```text
We need to migrate our internal documentation to a new tool in 8 weeks.
The team has 2 technical writers and 1 engineer.
Some documents are outdated.

Analyze this step by step and suggest a migration plan.
```

```text
We need to choose between building a feature in-house or buying a third-party tool.
Budget is limited, and the deadline is 2 months.

Analyze this step by step and recommend the best option.
```

```text
We need to plan a product launch campaign for a new mobile app.
The launch date is in 6 weeks.
The team has marketing, design, and sales support.

Analyze this step by step and create a launch plan.
```

---

### 4. Prompt Chaining

Break one large task into smaller prompts. The output from one step is used in the next step.

This is useful when a task is too big, has multiple stages, or needs quality checks between steps.

**Example:**

```text
Goal: Create a blog post for a new productivity app.

Step 1 Prompt:
Summarize the app features and target audience.

Step 2 Prompt:
Using the summary, create 5 blog post title ideas.

Step 3 Prompt:
Using the chosen title, write a blog outline with sections.

Step 4 Prompt:
Using the outline, write the final blog post in a professional tone.
```

**Why this works:**

* easier to control each stage
* improves quality step by step
* simpler to debug and refine
* reusable workflow for repeated tasks

**Best for:** content creation, automation, multi-step tasks, reliable processes.

---

### User Test Prompts

Use these prompts one step at a time:

```text
Step 1:
Summarize this product:
An AI note-taking app for remote teams that turns meetings into action items.
```

```text
Step 2:
Using the summary above, generate 5 blog post titles.
```

```text
Step 3:
Using title #2, create a blog outline.
```

```text
Step 4:
Using the outline above, write the final blog post.
```

---

### 5. RAG / Grounding

Give the model trusted external information to use when answering.

Instead of relying only on memory, the model uses provided documents, policies, notes, or search results as context.

This is useful when accuracy matters or information changes often.

**Example:**

```text
You are an HR assistant.
Use only the policy below to answer the employee question.
If the answer is not in the policy, say: Not found in policy.

Policy:
- Employees receive 20 vacation days per year.
- Unused days can roll over up to 5 days.
- Vacation requests must be submitted 2 weeks in advance.

Employee question:
Can I carry over 8 unused vacation days to next year?
```

**Why this works:**

* uses trusted source material
* reduces hallucinations
* keeps answers aligned with real rules
* works with changing information

**Best for:** internal knowledge bases, policies, documentation, accurate answers.

---

```mermaid
graph TD
    A[User Prompt] --> B[[Search / Retrieval]]
    B <--> C[(Knowledge Base: Vector DB / Docs)]
    B --> D[Relevant Context]
    D --> E[LLM + Augmented Prompt]
    A --> E
    E --> F[Generated Response]
    
    style C fill:#f9f,stroke:#333,stroke-width:2px
    style E fill:#bbf,stroke:#333,stroke-width:2px
```

### User Test Prompt

Paste your own source text, then ask a question.

```text
Use only the information below to answer the question.
If the answer is missing, say: Not found.

Source:
[Paste your document, notes, policy, or article here]

Question:
[Ask your question here]
```

### Test Examples

```text
Source:
Our support team is available Monday to Friday, 9 AM to 6 PM.
Live chat is closed on public holidays.

Question:
Is live chat available on Saturday?
```

```text
Source:
The Pro plan includes unlimited projects and team collaboration.
The Free plan includes up to 3 projects.

Question:
Which plan allows unlimited projects?
```

```text
Source:
Employees can work remotely up to 3 days per week with manager approval.

Question:
Can employees work remotely every day?
```

---

| Technique        | Best Use          | Real Support Example        |
|------------------|-------------------|-----------------------------|
| Zero-Shot        | Simple tasks      | Write a reply               |
| Few-Shot         | Repeated patterns | Classify tickets            |
| Chain of Thought | Complex reasoning | Solve multi-issue complaint |
| Prompt Chaining  | Multi-step tasks  | Process support tickets     |
| RAG / Grounding  | Accurate facts    | Use refund policy           |

---

<a id="section-7"></a>

## 7. Limitations of Generative AI

Generative AI is powerful and useful, but it is not perfect. Understanding its limitations is important for using it safely, effectively, and responsibly.

---

### 1. Hallucinations

Generative AI can sometimes produce information that is incorrect, misleading, or completely made up.

* It may generate confident answers that are not true
* It does not “know” facts—it predicts likely text based on patterns

**Example:**
An AI might invent a statistic, a source, or even a non-existent feature.

---

### 2. Bias

AI models learn from large datasets that may contain biased or unbalanced information.

* Outputs can reflect social, cultural, or historical biases
* Responses may unintentionally favor certain perspectives

**Implication:**
Bias can affect fairness, especially in sensitive areas like hiring, healthcare, or decision-making.

---

### 3. Incomplete or Missing Context

AI responses may miss important details or misunderstand the situation.

* The model only knows what is in the prompt and its context window
* Missing context can lead to shallow or partially correct answers

**Tip:**
Provide clear context in your prompts to improve accuracy.

---

### 4. Overconfidence

AI often presents answers in a confident tone—even when the answer is wrong.

* It does not indicate uncertainty unless explicitly instructed
* This can make incorrect information seem trustworthy

---

### 5. Lack of Real Understanding

Generative AI does not truly “understand” meaning like a human.

* It works by recognizing patterns, not by reasoning or awareness
* It cannot verify facts or think independently

---

### 6. Sensitivity to Prompt Quality

The quality of the output depends heavily on the quality of the prompt.

* Vague prompts → vague or incorrect answers
* Clear prompts → more accurate and useful results

---

### 7. Not Suitable for High-Stakes Decisions

AI should be used carefully in situations where accuracy is critical.

Examples include:

* medical advice
* legal decisions
* financial planning
* safety-critical systems

**Best practice:**
Always include human review in important decisions.

---

### How to Use AI Responsibly

To reduce risks and improve reliability:

* Verify important information from trusted sources
* Provide clear and specific prompts
* Use grounding (trusted documents or data) when accuracy matters
* Avoid sharing sensitive or confidential information
* Keep a human in the loop for critical tasks

---

### Key Takeaways

* Generative AI can produce incorrect or biased outputs
* It does not truly understand information—it predicts patterns
* Output quality depends strongly on the prompt and context
* Human review is essential, especially in high-stakes situations
* Responsible use improves both safety and effectiveness

---
