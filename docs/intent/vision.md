# Vision

## The problem

Someone who runs a small shop in India may not know what Form 16 is, what the "old" and
"new" tax regimes are, or whether they need GST registration. Most tax tools expect them
to know, because they begin with a form.

## The idea

MyCA begins with a conversation. The user says "I run a small shop, help me with my
taxes", and MyCA asks simple questions, one at a time. It works out for itself which
rules, calculations and documents apply. It asks for a document only when it needs one,
and explains what it is and where to get it.

## Who it is for

| Person | What they might say | What MyCA works out |
|---|---|---|
| Salaried employee | "My company cuts tax. Do I still have to do anything?" | Which regime costs less, and whether tax is due or refundable |
| Shop owner | "I sell clothes. Do I need GST?" | Whether registration applies, and what records to keep |
| Freelancer | "Clients pay me after cutting some money" | How that cut counts towards their tax |

These are examples for design and testing, not real users.

## The second goal: learning

MyCA is also a project for learning agentic AI. Each phase teaches one new idea, and the
code calls the model directly so that nothing important is hidden. When a clever solution
and an understandable one compete, choose the understandable one.

## What success looks like

- A person with no tax knowledge can finish the interview without looking anything up.
- Every number comes from tested code, and every rule has an official source.
- The owner can explain how every part of the agent works.
