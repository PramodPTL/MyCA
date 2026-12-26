# Architecture

## Today: phase 1

MyCA is a Python program that runs in a terminal.

```mermaid
flowchart LR
    U[You, in the terminal] <--> C[chat.py<br/>the agent loop]
    C <-->|whole conversation| M[Gemini API<br/>the model]
    C -->|save_answer| A[answers.py]
    A --> F[(my_answers.json)]
```

| File | Job |
|---|---|
| `chat.py` | The system prompt, the tool description, the agent loop and the terminal screen |
| `answers.py` | The list of things to find out, and saving and loading answers |
| `my_answers.json` | Your answers. Created when you chat, and never uploaded to GitHub |
| `tests/` | Tests that use a fake model |

### What happens when you type a message

```mermaid
sequenceDiagram
    participant You
    participant Chat as chat.py
    participant Model
    You->>Chat: I earn 9 lakh a year from my job
    Chat->>Model: system prompt, tools, all messages
    Model->>Chat: please run save_answer(salary, 9 lakh a year)
    Chat->>Chat: check it and save it
    Chat->>Model: the same conversation, plus "Saved."
    Model->>Chat: Do you pay rent for your home?
    Chat->>You: Do you pay rent for your home?
```

### Four ideas to understand

1. **The model has no memory.** Every request sends the whole `messages` list again.
2. **The model can't run code.** It sends a tool name and inputs. Our code decides whether
   to run it, and sends back the result.
3. **The loop makes it an agent.** `get_reply` keeps going until the model stops asking for tools.
4. **Model output is untrusted input.** `save_answer` checks the field and value. If they are
   wrong, the error goes back to the model so that it can correct itself.

## Where it is going

This is the plan, not something that exists yet.

```mermaid
flowchart TB
    V[Voice, phase 6] --> W
    W[Web page, phase 5] <--> B[Backend, phase 5]
    B <--> L[Agent loop, phase 1]
    B <--> D[(Database, phase 5)]
    L <--> M[Model]
    L --> T1[save_answer, phase 1]
    L --> T2[Tax calculator, phase 2]
    L --> T3[Document reader, phase 3]
    L --> T4[Official guidance search, phase 4]
```

Each new skill is one more tool, and the loop stays almost the same. Keep the terminal code
(`print` and `input`) out of `get_reply`, so that a web page can use the same loop later.
