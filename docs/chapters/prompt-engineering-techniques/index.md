---
chapter: 8
title: "Prompt Engineering Techniques"
---

# Chapter 8: Prompt Engineering Techniques

*Chapter overview coming soon.*

## Episodes

<!-- episode-list -->

## Chapter Slides { #chapter-slides }

Full lecture decks for this chapter. Slides for each episode will replace these as the decks are split by episode.

??? slides "Full lecture deck: Prompt Engineering"
    <div style="position:relative;padding-top:56.25%;height:0;overflow:hidden;">
      <iframe src="https://docs.google.com/file/d/1Gz6uBhgBpJSmfXDLVsOWG8BWiG_X_MfD/preview" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="autoplay" allowfullscreen></iframe>
    </div>

    [Download the slides (PPTX)](../../assets/slides/legacy/episode051.pptx)

## Class Activities

*No class activities yet.*

## Homework

<!-- Formerly question 051.1 -->
??? homework "Prompt Techniques on MMLU-Pro and Creative Writing"
    episode: 8.1, 8.2
    type: Experiment

    **Background:**
    Prompt engineering techniques can improve performance on tasks that require reasoning, structure, tone control, and constraint-following. In this homework, you will apply multiple techniques and evaluate whether they are actually helpful. 

    **Instructions:**
    Using the prompt engineering techniques explored in class (choose from **Few Shot**, **Role Based**, **Chain of Thought (CoT)**, **Emotion Prompting**, **Code Execution**, **Rephrase and Respond (RaR)**, or **Take a Step Back**), select two techniques and apply them in two settings:

    1. **MMLU-Pro**

    * Select one question from the MMLU-Pro dataset.
    * Read the original source paper for each technique you chose so you understand how the authors used it
    * Apply the technique to the problem from the MMLU-Pro dataset
    * Bounus: Find a prompt in the MMLU-Pro data set that the model gets wrong initally but when you apply one of the techniques the model gets it correct.

    2. **Creative writing constraint task**

    * Use the same two techniques on the prompt:
      “In 200 words or less write a story about a dog who goes to the store.”

    Prepare a short report that addresses the following:

    * The two techniques you selected and a shrot summary of what they are
    * The MMLU-Pro question you used (copy/paste it into your report)
    * Your baseline prompt (no technique) and outputs
    * Your technique prompts and outputs (include screenshots of your prompts)
    * Was each technique helpful?
    * When / what types of tasks would you consider using the technique for?

<!-- Formerly question 051.5 -->
??? homework "Grounding to Reduce Hallucinations — “Manual RAG” Comparison"
    episode: 8.3
    type: Experiment

    **Background:**
    One way to reduce hallucination is to provide relevant source text inside the context window (a simplified version of the idea behind Retrieval Augmented Generation, RAG). 

    **Instructions:**
    Choose a short source of truth (one):

    * A 300–800 word excerpt from a credible article you paste into the chat, or
    * A short course reading excerpt you paste into the chat

    Write **8 factual questions** that can be answered using only that excerpt.

    Run two conditions in separate new chats:

    * **Condition A (Ungrounded):** Ask the 8 questions without providing the excerpt
    * **Condition B (Grounded):** Paste the excerpt first and instruct:
      “Answer using only the provided text. If the answer is not in the text, write: ‘Not in the text.’ Quote the sentence(s) you used.”

    Prepare a short report that addresses the following:

    * The excerpt you used
    * Your 8 questions
    * A table comparing A vs B: correct / incorrect / “not in the text”
    * At least 2 examples where grounding changed the outcome (with screenshots)

<!-- Formerly question 051.8 -->
??? homework "Prompt Optimization — Iteration and Scoring (OPRO-Inspired)"
    episode: 8.5, 8.13
    type: Experiment

    **Background:**
    Prompt optimization can be treated like an iterative improvement problem: you propose a prompt, evaluate the result, and revise. This aligns with the idea of optimization-by-prompting (OPRO) and structured iteration workflows like “The Intern Method.” 

    **Instructions:**
    Choose one target task:

    * A short essay, a study guide, a structured explanation, or a small coding task

    Create a rubric with **4 criteria**, each scored **0–5** (total 20). Example criteria: correctness, completeness, structure, clarity.

    Run **5 iterations**:

    * Iteration 0: baseline prompt
    * Iterations 1–4: revise your prompt to increase your rubric score
    * Each iteration must include your rubric (paste it) and you must record the score

    Prepare a short report that addresses the following:

    * Your rubric
    * Your 5 prompts (Iter 0–4)
    * Scores per iteration (table or chart)
    * What specifically you changed each iteration and why
    * Screenshots of Iter 0 and Iter 4 outputs (minimum)

<!-- Formerly question 051.7 -->
??? homework "Managing Tone — Emotion Prompting vs Neutral Prompting"
    episode: 8.8
    type: Experiment

    **Background:**
    Prompting can intentionally shape tone and affect the style and persuasiveness of output. Emotion prompting is one technique for steering tone. 

    **Instructions:**
    Pick one topic that can be written in multiple tones (examples: “AI in hiring,” “AI in education,” or “AI in healthcare”).

    In separate new chats, generate three versions of the same response:

    * **A. Neutral / objective tone**
    * **B. Emotion-prompted tone** (e.g., urgent, inspiring, cautious, empathetic—choose one)
    * **C. Professional memo tone** (e.g., concise and action-oriented)

    Prepare a short report that addresses the following:

    * The three prompts you used and why you wrote them that way
    * The three outputs
    * A comparison of tone, clarity, and bias/assumptions
    * Which tone is most appropriate for (1) students, (2) executives, and (3) the general public?

    Include screenshots of prompts and outputs.

<!-- Formerly question 051.6 -->
??? homework "Understanding User Intent — RaR vs Take-a-Step-Back"
    episode: 8.11, 8.12
    type: Experiment

    **Background:**
    Some prompts are ambiguous and cause the model to guess the user’s intent. Techniques like **Rephrase and Respond (RaR)** and **Take a Step Back** can improve intent understanding and reduce unhelpful assumptions. 

    **Instructions:**
    Create **5 ambiguous questions** (e.g., “Should I do it?”, “Is it safe?”, “What’s the best option?”).

    For **two** of your ambiguous questions, test all three conditions in separate new chats:

    * **A. Baseline:** Ask the question as-is
    * **B. RaR:** “First rephrase my question to be more precise, then answer.”
    * **C. Take-a-Step-Back:** “Before answering, list assumptions you might be making and what you’d need to know. Then answer and clearly state your assumptions.”

    Prepare a short report that addresses the following:

    * Your ambiguous questions
    * Screenshots of A/B/C for at least **two** questions
    * Which method reduced assumptions the most?
    * Which produced the most useful answer and why?
