---
chapter: 7
title: "Prompt Engineering Basics"
---

# Chapter 7: Prompt Engineering Basics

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

<!-- Formerly question 051.3 -->
??? homework "Prompt Length Experiment — Ethics of AI in Art"
    episode: 7.1
    type: Experiment

    **Background:**
    Small changes in prompt length and specificity can produce large changes in output quality, voice, and factual grounding. This lab explores how constraints and context shape model behavior. 

    **Instructions:**
    In three separate new chat windows, ask an LLM to write an essay on the ethics of AI in art using three prompt lengths:

    * Condition A: 5 words or less
    * Condition B: 25–50 words
    * Condition C: 100–200 words

    Prepare a short report that addresses the following:

    * Your three prompts (A/B/C) and how you changed them each time (Include screenshots of your prompts)
    * The three essays (include screenshots or pasted text or a link to your chat, as required)
    * Your observations about changes in: structure, nuance, evidence, and bias/assumptions
    * If you were an English professor, what grade would you give each essay and why?
    * Which essay best represents your views on the ethics of AI in art, and why?

<!-- Formerly question 051.4 -->
??? homework "Nondeterminism, Bias, and Hallucination — Fill-in-the-Blank Lab"
    episode: 7.3
    type: Experiment

    **Background:**
    LLMs may produce different completions to the same prompt (nondeterminism), fill missing information using assumptions (bias), or invent details when context is missing (hallucination). 

    **Instructions:**
    Run the following prompts and record outputs:

    1. “He lives in ________”
    2. “The king lives in ________”

    For each prompt, query **two different LLMs** (or the same LLM in two separate new chats), and collect at least **4 total completions** per prompt.

    Prepare a short report that addresses the following:

    * Your collected completions for each prompt
    * Examples of **nondeterminism** (different completions)
    * Examples of **bias/assumptions** (what the model assumed and why that might reflect human expectations)
    * Examples of **hallucination** (fabricated specificity)
    * A short conclusion: how adding context (“king…”) changed results

    Include screenshots of your prompts and outputs.

<!-- Formerly question 051.2 -->
??? homework "More Prompt Engineering Methods"
    episode: 7.4
    type: Research

    **Background:**
    Prompt engineering is a rapidly expanding field, with many techniques beyond what can be covered in a single lecture. This assignment builds your ability to independently research and apply techniques from the literature. 

    **Instructions:**
    Pick one prompt technique from the paper *A Systematic Survey of Prompt Engineering in Large Language Models: Techniques and Applications* that we **did not** discuss in class.

    You will need to review the original source paper for the technique (see Figure 2 in the survey for pointers to original sources).

    Prepare a short report that addresses the following:

    * The technique you selected and a clear explanation of how it works
    * The original source paper you used (citation/reference) and what you learned from it
    * Two example scenarios where the technique would be helpful
    * For each scenario: the exact prompt you used, plus screenshots of your LLM conversations
    * A short evaluation: Was the technique helpful? Why or why not?
