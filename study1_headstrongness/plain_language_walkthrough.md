> **English translation** of `study1_headstrongness/original_es/explicacion_paso_a_paso.md`.

# What we did, step by step (in plain language)

## The idea
The goal was a doctoral thesis looking for something a child does that helps predict whether they will become entrepreneurial as an adult. That requires a survey that follows the same people for many years, and one exists: the NLSY79 in the United States. It has followed thousands of women since 1979 and, later, their children from infancy to adulthood.

## Step 1. Finding the idea
Several unusual childhood candidates were proposed (fear of strangers, age at first walking, activity level). For each, we checked what data existed and how many people had adult data. Fear of strangers looked attractive, but the measure was poor (most mothers said the child "almost never" showed fear) and the thesis would have been weak.

## Step 2. Changing the idea honestly
We looked for something more solid and chose **headstrongness**: mothers answer a question about how headstrong the child is every two years, so there is a good, repeated measure (a child's score correlates about .57 with their own score two years later). The idea is that a more headstrong child might be more independent and, as an adult, more likely to work for themselves.

## Step 3. The plan, written before looking at anything
A document was written saying what would be tested, with which data, which numbers would be used and which calculation would be run. This was done **before** looking at whether headstrongness was related to self-employment. It is like placing a bet before the ball rolls: nobody can later say the question was changed to make the result look good.

## Step 4. Proving the machine works
Before using the real data, the program was tested with an invented outcome:
- With a purely random outcome, the program found nothing that repeated.
- With an effect deliberately hidden in headstrongness, it found it.
So we know the program does not invent effects and that it does detect large ones.

## Step 5. The automated search
The question was whether the brute force of an AI could discover things. It was done in the way that does not deceive: the program tested **614** childhood characteristics (play, home, health, behavior...) in half of the families, chose the 10 that looked best and tested them again in the **other half**, which it had not seen. If something is true, it repeats in both halves; if it is chance, it does not.

## Step 6. Dating the plan
We wanted proof that the plan existed before the results. OSF and Zenodo would not let the author create an account, so the plan was uploaded to **GitHub** (a public repository) and a "digital fingerprint" (hash) was computed for each document, which changes if a single comma is touched. The author emailed it to himself. Before running the data, two pending details were closed and the plan was uploaded again (that version is also dated).

## Step 7. Running the real data
It was run once, on December 15, 2026.

**Headstrongness result.** More headstrong children work for themselves only slightly more often (7% higher relative probability, with a lot of uncertainty). With the rules we set, **this is not enough to call it confirmed**. It also does not change between males and females. For incorporated businesses there is no relationship.

**A lead.** Comparing siblings of the same mother, the more headstrong one has a somewhat higher probability of working for themselves (about 2 percentage points more). This is the only promising thing, but it cannot be considered confirmed.

**Result of the search over 614 characteristics.** Only one "repeated", but it was an error of my program: an administrative question where almost everyone answered "yes" and only ten children answered "no", and those ten produced the effect. It does not count. In other words, **no predictor was found**.

## Step 8. The final manuscript
The full manuscript was written (`study1_headstrongness/manuscript_en.md`, with a Spanish version in `manuscrito.md`) with the result exactly as it came out, including the errors, the list of things that could not be done (for example, reading one article in full) and the statement that the AI did the work under the author's direction.

## What it means
- A child's headstrongness does not strongly predict that they will become entrepreneurial as an adult.
- That is also a scientific result, because it was well measured and honestly reported.
- What remains: review the manuscript, check the references and find where to publish it or integrate it into the thesis.

## What was left pending or could not be done
- Read the Obschonka article in full (the publisher blocked it).
- Verify the references before publication.
