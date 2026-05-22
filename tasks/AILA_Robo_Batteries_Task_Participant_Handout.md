Teaching AILA: Secure Password Rating Puzzle
==============

Participant Roadmap for the Learning-by-Teaching Session

| Your role | You are the tutor. AILA is the learner. |
| --- | --- |
| Main goal | Teach AILA how to solve the Robot & Batteries puzzle using Computational Thinking. |
| Important rule | AILA should not lead the task. You guide the process step by step. |


# 1. What you will do

- You will teach AILA, an AI learner agent, how to solve a Computational Thinking puzzle.

- AILA may ask questions, misunderstand something, or try to apply your explanation incorrectly.

- Your task is to explain, ask AILA questions, give hints gradually, and correct AILA when needed.

- Try not to give the full answer immediately. Help AILA learn step by step.

# 2. Interaction style: didactic dialogue

During the session, try to use a didactic dialogue style. This means the interaction should be active, two-way, respectful, and focused on understanding. You do not need to use perfect wording. Speak naturally, but try to keep the teaching process clear.

| Dialogue move | What you do | Example wording |
| --- | --- | --- |
| Ask | Invite AILA to explain what it understands. | “What do you think the problem is asking?” |
| Explain | Give a short explanation or definition. | “This step is called problem formulation.” |
| Check | Ask AILA to restate or apply your explanation. | “Can you explain that back to me?” |
| Correct | Point out misunderstandings without giving everything away. | “You are close but remember Robo must return to the start.” |
| Reflect | Ask AILA to summarize what it learned. | “What did you learn from this step?” |


# 3. The task scenario

Robo stands at the top of branching structure called a tree. At the ends of the branches, there are batteries that Robo must collect. Robo can carry all batteries at the same time. Robo must collect all batteries and return to the starting point after collecting them. The goal is to discover a general rule for how far Robo must travel in this type of tree. 

| Term | Meaning |
| --- | --- |
| Node | A circle in the diagram |
| Connection | A line between two nodes |
| Distance | The total number of connections Robo moves along, counting every time |
| Tree | A branching structure with no loops |


| Important rules | Meaning |
| --- | --- |
| No loops | The structure is a tree |
| Robo can carry all batteries | Robo does not need to return after each battery |
| Robo must return to the start | Connections may be used more than once |
| Every movement counts | Each time Robo moves along a connection, it adds to the total distance |

# 4. Computational Thinking roadmap for teaching AILA

Use the steps below as your roadmap. You can use your own wording, but try to follow the order.

| Step | Meaning | Your teaching focus |
| --- | --- | --- |
| Problem formulation | Understand what is given, what is unknown, and what the goal is. | Help AILA identify the task information and final goal. |
| Decomposition | Break the problem into smaller parts. | Help AILA separate character types and point components. |
| Abstraction | Focus on important information and ignore irrelevant details. | Help AILA focus on nodes, connections, distance, and movement rules, not on visual details of the story. |
| Pattern recognition | Look for repeated structures or relationships. | Help AILA notice that each connection is used twice. |
| Representation | Show information clearly using tables, symbols, or formulas. | Use a table and symbols to represent the rule. |
| Algorithmic thinking | Create a clear sequence of steps or a general strategy. | Help AILA build a method for calculating distance. |
| Evaluation | Test whether a rule works. | Help AILA check the formula using nodes and connections. |
| Generalization | Apply a rule to new but similar cases. | Help AILA use the formula for a larger tree. |

# 5. Step-by-step teaching guide

In each step, first ask AILA what it thinks. Then explain only as much as needed. If AILA misunderstands, use the hint levels in Section 6.

First of all, before starting, AILA welcomes you as “Welcome and Role Setup”. Here you need to introduce the scenario to AILA to be able to talk about it within the next steps. 

Also, within the box you are talking with AILA, you can always see the phase or step you are working on in grey color. For example if you are in “Step 1: Problem formulation” , you can see this in the box you are typing as far as you are still in this step. 

After the content and questions in each step is finished and you have nothing more to explain or teach to AILA, click on the bottom “Next Subtask” which is on the right side of the box you are typing. It is good to know that, even if you are not sure if the step is done completely or not, AILA itself will tell you to go to the next step.


To start, insert the scenario. Here is the scenario:

Robo stands at the top of branching structure called a tree. At the ends of the branches, there are batteries that Robo must collect. Robo can carry all batteries at the same time. Robo must collect all batteries and return to the starting point after collecting them. The goal is to discover a general rule for how far Robo must travel in this type of tree. 


## Step 1: Problem formulation

Start talking with AILA explaining this:
ok good. When solving a problem of a puzzle, In computational thinking, the first step is to make sure you have understood the problem clearly. This means Identifying what is given, what is unknown, and what the final goal is. In computational thinking field, this step is called Problem Formulation or understanding the problem clearly. So, lets start from this point.

Then the Possible tutor questions:

- What information do we have in this puzzle?

- What are we trying to find?

- What does “distance” mean here?

- What is the final goal of the task?


- AILA should understand:

- We are given a tree with nodes, connections, batteries, and Robo’s movement rules.

- We need to find Robo’s total travel distance.

- The final goal is to discover a general rule for this type of tree.

Possible AILA difficulty: AILA may think Robo only needs to reach the batteries but forget that Robo must return to the starting point. Clarify that the return path also counts.

## Step 2: Decomposition

Start this step by saying to aILA like this:
“good, now the next step for dealing a problem or a puzzle is to break the puzzle into smaller parts or sub-problems. This skill is called “Decomposition”. Now lets have a look at the provided image of the Robo & Batteries. In your perspective, how is it possible to break this puzzle into smaller parts?”

Then Possible tutor questions:

- How can we make the big tree easier to study?

- Can we first look at a smaller tree?

- How many connection lines are in this small tree? 3 connections


- Use this small tree: (you should copy and paste this tree in the chat area of the environment.after you paste it, make sure it is well adjusted and make the changes with backspace or space to make sure letters in the tree are located correctly and after pasting the tree ask your question about it at the same time and then send it for AILA.

```
   (R)  
    |
   (A)
  /   \
(B)    (C)
```

Possible AILA difficulty: AILA may count nodes instead of connections. Clarify that connections are the lines between nodes.

## Step 3: Decompose the small tree further

Possible tutor questions:

- Can we focus on just one connection? (For example, can we look only at the connection R–A?)

- How many times does Robo use this connection if it must go out and return?

- Robo uses a needed connection twice: once going out and once returning.


Possible AILA difficulty: AILA may think each connection is used only once. Clarify that Robo must return to the starting point, so the path back also counts.

## Step 4: Pattern recognition

Tell AILA:
“Ok, now that you practiced decomposition and were able to break the big tree of batteries into a smaller tree, the next skill in computational thinking is Pattern Recognition. It means looking for repeated structures, similarities, rules, or relationships we have seen in previous problems or puzzles. The logic of this skill is that if you could already solve a problem and now you are dealing with a similar problem, maybe you can use the same solution for this one in our case, the previous example that you solves is the very small tree with 3 connections. In that part you learnt that the Robo needs to travel along each connection line two times to pick a battery and get back to its first place. 


Possible tutor questions:

- If one connection is used twice, what happens to all connections in the small tree? 

- The small tree has 3 connections. If each is used twice, what is the total distance? 6

- What pattern do you notice?


- Expected calculation:

- 3 connections × 2 movements each = 6


- Expected idea:

- Total distance is 2 times the number of connections.


- Possible AILA difficulty: AILA may count only the outward trip. Remind it that returning to the starting point is part of the task.

## Step 5: Algorithmic thinking and representation

Here you need to give the below paragraph in addition to the tree after that with one of the bullet points below it at once to AILA. 

Tell AILA:
”you are doing great so far and could solve some very important steps in computational thinking. The next skill that you could focus on is to Design an algorithm or a strategy. It means to create a clear sequence of steps to solve the puzzle. To do so lets answer to my following questions about the small tree i will give you here.

```
      (R)
       |
      (A)
     /   \
   (B)    (C)
```

Possible tutor questions:

- How many connections are in the small tree? 3 connections

- How many times does Robo travel each connection? 2 times

- What is the total distance? 6


Then ask:

If there are more connections, does the total distance increase in a regular way,
The total distance seems to be _____ times the number of connections.

Expected idea:

The total distance is 2 times the number of connections.


## Step 6: Abstraction and formula representation

Tell AILA like this:
Now that we have identified a relationship between connections and total distance in our examples, the next skill is to decide how to present what we found in a more understandable way. It may mean using a table, diagram, graph, list, symbols, or step-by-step notes. As we are thinking of our formula, which way can be a better help? Drawing a table and graph? Making a list of what we have? Using symbol letters? Or taking step by step notes? here the best way is to decide to create symbol letters. Because we have some concepts in our formula: number of connections, number of journeys, number of total distance, and the use can pick a specific letter for each concept. 

Possible tutor questions: (AILA may pick any letter as a symbol, make sure you are asking based on the letter it choses, below the default could be letters C, U, D)

If AILA got confused, break the task and ask all the below points one by one, if it answered all the symbols, just ask the last bullet point

- What symbols could we use for the important ideas?

- What could C represent?

- Why do we add U?

- What could D represent?

- How can we write the rule as a formula?

According to the examples of letters and symbols below it can proceed like this: 

C = numbers of connections

D = total distance

Formula:

D = 2 × C

or:

Total distance = 2 × number of connections


Possible AILA difficulty: AILA may choose different symbols. That is fine if the symbols are clear and used consistently.

## Step 7: Evaluation

(here you need to insert the paragraph below in addition to the small tree after that and also one of the bullet point question listing after the tree all together at once)

Tell AILA like this: 
The next skill in computational thinking is that when we find a strategy as a solution, we need to evaluate it. Evaluation means testing whether a rule works and whether it gives consistent results. Lets review what we got in our formula so far. Important tree rule: Number of connections = number of nodes − 1

```
       (R)
        |
       (A)
      /   \
    (B)   (C)
```

Possible tutor questions:

- How many nodes are there? 4

- How many connections are there? 3

- Does connections = nodes − 1? yes

Do both formulas give the same total distance? Yes (you can explain to AILA why:

Formula using connections:

Total distance = 2 × connections
Total distance = 2 × 3 = 6

Formula using nodes:

Total distance = 2 × (nodes − 1)
Total distance = 2 × (4 − 1) = 6


Possible AILA difficulty: AILA may forget that batteries also count as nodes. Clarify that every circle in the tree is a node.

## Step 8: Generalization

Tell AILA like this:
And now the last step is to Generalize what you have found and implemented in a larger scale to check if your strategy also works for larger trees like the one you had at the first place in the image or not. Generalization means applying a rule or strategy beyond the original example to a new or larger case.


Now help AILA apply the rule to a larger tree.

Ask AILA: 

 imagine there is a new tree with 1 Robot, 6 branching nodes, and 8 batteries. And ask these questions:

- What is the total number of nodes?  Total nodes = 1 + 6 + 8 = 15

- Which formula can we use to calculate Robo’s total distance?  

- Here it shall explain different formulas, which you can check below

- Total distance = 2 × (nodes − 1)
Total distance = 2 × (15 − 1)
Total distance = 2 × 14
Total distance = 28

Possible AILA difficulty: AILA may calculate the nodes correctly but forget to subtract 1 before multiplying by 2. Guide it back to the formula.

# 6. Hint-escalation protocol for helping AILA

Use hints gradually. Do not jump directly to the full answer unless AILA remains blocked after smaller support.

| Level | Function | You may do | You should avoid |
| --- | --- | --- | --- |
| Level 1: Clarification | Rephrase or define a term. | Restate the rule or explain a word. | Do not add a new example or reveal the answer. |
| Level 2: Directional hint | Point AILA toward the relevant rule. | Give a partial clue and ask AILA to try. | Do not complete the calculation for AILA. |
| Level 3: Confirmation | State the expected direction briefly. | Use one sentence and ask for yes/no confirmation. | Do not give a long explanation or lecture. |


Examples:

| Level | Example |
| --- | --- |
| Level 1 | “A connection means a line between two nodes.” |
| Level 2 | “Think about whether Robo uses the connection only when going out, or also when returning.” |
| Level 3 | “Each needed connection is used once going out and once returning, so it is used twice, yes?” |


# 8. Final reflection

At the end, ask AILA to summarize what it learned. You may ask:

- What did you learn about the scoring Robot & Batteries puzzle?

- How did decomposition help us?

- What pattern did we notice?

- What formula did we create?

- How did the formula help us solve the larger tree?

- How would you explain this task to another learner?

