---
chapter: 3
title: "Introduction to Neural Networks"
---

# Chapter 3: Introduction to Neural Networks

*Chapter overview coming soon.*

## Episodes

<!-- episode-list -->

## Chapter Slides { #chapter-slides }

Full lecture decks for this chapter. Slides for each episode will replace these as the decks are split by episode.

??? slides "Full lecture deck: On the Origin of Perceptrons"
    <div style="position:relative;padding-top:56.25%;height:0;overflow:hidden;">
      <iframe src="https://docs.google.com/file/d/1WG-dVNldC33PtoX-QTQDc8yYIILHoufr/preview" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="autoplay" allowfullscreen></iframe>
    </div>

    [Download the slides (PPTX)](../../assets/slides/legacy/episode021.pptx)

??? slides "Full lecture deck: The Multilayer Perceptron"
    <div style="position:relative;padding-top:56.25%;height:0;overflow:hidden;">
      <iframe src="https://docs.google.com/file/d/1lCmCBgTsb_3_Vru-1bAZUzKnK5yrh67c/preview" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="autoplay" allowfullscreen></iframe>
    </div>

    [Download the slides (PPTX)](../../assets/slides/legacy/episode022.pptx)

??? slides "Full lecture deck: The Expression of Digits in Machines"
    <div style="position:relative;padding-top:56.25%;height:0;overflow:hidden;">
      <iframe src="https://docs.google.com/file/d/1jt6oaBkRkwOHg60OjBaf_-_L4AHlj4VI/preview" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="autoplay" allowfullscreen></iframe>
    </div>

    [Download the slides (PPTX)](../../assets/slides/legacy/episode023.pptx)

??? slides "Full lecture deck: Hello AI"
    <div style="position:relative;padding-top:56.25%;height:0;overflow:hidden;">
      <iframe src="https://docs.google.com/file/d/12ibT1HghnrcxPyJYq_D73lI4Y82HWONI/preview" style="position:absolute;top:0;left:0;width:100%;height:100%;border:0;" allow="autoplay" allowfullscreen></iframe>
    </div>

    [Download the slides (PPTX)](../../assets/slides/legacy/episode024.pptx)

## Class Activities

*No class activities yet.*

## Homework

<!-- Formerly question 021.3 -->
??? homework "Logical OR with a Single Perceptron"
    episode: 3.3
    type: Calculation / Analysis

    **Background:**
    In lecture, we used a single perceptron to model the Logical AND function by defining inputs, initializing weights and a bias, computing the weighted sum, applying an activation function, and then using an error-correction update when the perceptron produced an incorrect output. In this problem, you will repeat that process for the Logical OR function and perform one explicit learning update. 

    **Instructions:**
    Logical OR (inclusive OR) outputs `1` when at least one input is `1`, and outputs `0` only when both inputs are `0`. A truth-table hint is available in the semantics section of the Logical Disjunction article. [Wikipedia](https://en.wikipedia.org/wiki/Logical_disjunction)

    Prepare a short report that addresses the following:

    - Draw the truth table for Logical OR with inputs ((0,0), (0,1), (1,0), (1,1)) and the corresponding outputs
    - Draw a perceptron diagram like the one used in class (two inputs, two weights, a bias term, and an activation function) 
    - Initialize the perceptron with (w_1 = 0), (w_2 = 0), and (b = 0)
    - For each input pair ((0,0)), ((0,1)), ((1,0)), and ((1,1)), show the full forward-pass calculations:

      - the weighted sum (including the bias)
      - the activation output (your predicted output) Use the >0 activation function from the lecture.
    - Identify one input case where the perceptron’s predicted output is incorrect relative to your truth table
    - Using the same error-correction approach shown in class, perform one update step using a learning rate of (0.1):

      - compute the error term (target − prediction) for your chosen incorrect case
      - show the updated values of (w_1), (w_2), and (b) after the update
    - Briefly explain (2–4 sentences) why the update moved the perceptron in the direction of the correct Logical OR behavior

<!-- Formerly question 021.4 -->
??? homework "Logical XOR with a Single Perceptron"
    episode: 3.3
    type: Calculation / Analysis

    **Background:**
    In lecture, we trained a single perceptron using an error-correction update rule on simple Boolean functions. Some Boolean functions (like AND and OR) are linearly separable and can be represented by a single perceptron. Others, like XOR, expose a fundamental limitation of single-layer perceptrons and motivated later developments in neural networks. 

    **Instructions:**
    Logical XOR outputs `1` when the two inputs are different and outputs `0` when the two inputs are the same. (A truth-table reference is available on Wikipedia.)

    Prepare a short report that addresses the following:

    - Draw the truth table for Logical XOR with inputs ((0,0), (0,1), (1,0), (1,1)) and the corresponding outputs ([XOR](https://en.wikipedia.org/wiki/Exclusive_or))
    - Draw a perceptron diagram like the one used in class (two inputs, two weights, a bias term, and an activation function) 
    - Initialize the perceptron with (w_1 = 0), (w_2 = 0), and (b = 0)
    - For each input pair ((0,0)), ((0,1)), ((1,0)), and ((1,1)), show the full forward-pass calculations:

      - the weighted sum (including the bias)
      - the activation output (your predicted output)
    - Identify one input case where the perceptron’s predicted output is incorrect relative to your truth table
    - Using the same error-correction approach shown in class, perform one update step using a learning rate of (0.1):

      - compute the error term (target − prediction) for your chosen incorrect case
      - show the updated values of (w_1), (w_2), and (b) after the update
    - After performing your update, briefly discuss whether you believe a single perceptron can learn XOR perfectly. Support your claim by referencing what you observed and what XOR requires geometrically (i.e., whether the classes can be separated by a single straight line). 


<!-- Formerly question 021.1 -->
??? homework "Parameters in a Single Perceptron"
    episode: 3.4
    type: Calculation / Analysis

    **Background:**
    The perceptron is one of the earliest models of an artificial neuron and consists of inputs, weights, a bias term, an activation function, and an output. In class, we examined the Logical AND perceptron as a concrete example and discussed the choices that must be made when defining a perceptron model. 

    **Instructions:**
    Using the Logical AND perceptron example discussed in lecture as your starting point, investigate how the number of parameters in a single perceptron changes as the size of the input increases.

    Prepare a short report that addresses the following:

    - Identify all of the parameters that must be chosen in the Logical AND perceptron example (e.g., weights, bias, activation-related choices)
    - State how many input values the Logical AND perceptron uses and how many total parameters this requires
    - Analyze what changes when the perceptron input size increases from 2 inputs to 3 inputs
    - Extend this analysis to input sizes of 5 inputs and 10 inputs
    - Describe how the total number of parameters grows as a function of the number of inputs
    - Define a formula that expresses the total number of parameters ( y ) as a function of the input size ( x )

    Your explanation should clearly connect each step back to the structure of a single perceptron and use concrete examples where appropriate.

<!-- Formerly question 021.2 -->
??? homework "Exploring Activation Functions"
    episode: 3.4
    type: Research

    **Background:**
    Activation functions determine how a perceptron or neural network transforms input signals into outputs. They introduce nonlinearity into the model, allowing neural networks to represent more complex relationships. Different activation functions have different mathematical properties that affect learning behavior and model performance.

    **Instructions:**
    Review the activation functions listed on the Wikipedia page for Activation Functions:
    [https://en.wikipedia.org/wiki/Activation_function](https://en.wikipedia.org/wiki/Activation_function)

    Select three different activation functions from the list. Using a graphing calculator such as Desmos ([https://www.desmos.com/calculator](https://www.desmos.com/calculator)), plot each activation function. You may copy and paste the function definitions directly into Desmos.

    Prepare a short report that addresses the following:

    - Identify the three activation functions you selected
    - Include a plot of each activation function over a reasonable input range (for example, (x = -5) to (x = 5))
    - Describe what makes each activation function mathematically and visually different from the others
    - Discuss how each activation function behaves for large positive and large negative input values
    - Explain why one activation function might be chosen over another in a neural network
    - Reflect on how the choice of activation function can influence learning and model behavior

<!-- Formerly question 022.1 -->
??? homework "Feedforward in a Multilayer Perceptron"
    episode: 3.5
    type: Calculation / Analysis

    **Background:**
    Single-layer perceptrons are limited in the types of functions they can represent. Multilayer Perceptrons (MLPs) extend this model by introducing hidden layers, allowing the network to learn nonlinear decision boundaries. In lecture, we walked through a feedforward example of an MLP to show how information flows forward through multiple layers.

    **Instructions:**
    Consider a neural network with an input layer, **two hidden layers**, each containing **two neurons**, and a single output neuron.

    Prepare a short report that addresses the following.

    ### Network Definition

    | Component              | Value |
    | ---------------------- | ----- |
    | Number of inputs       |       |
    | Hidden Layer 1 neurons | 2     |
    | Hidden Layer 2 neurons | 2     |
    | Output neurons         | 1     |
    | Activation function(s) |       |

    ---

    ### Input Values

    | Input | Value |
    | ----- | ----- |
    | (x_1) |       |
    | (x_2) |       |

    ---

    ### Hidden Layer 1 Feedforward Computation

    | Neuron    | Weights ((w_1, w_2)) | Bias | Weighted Sum | Activation Output |
    | --------- | -------------------- | ---- | ------------ | ----------------- |
    | (h_{1,1}) |                      |      |              |                   |
    | (h_{1,2}) |                      |      |              |                   |

    ---

    ### Hidden Layer 2 Feedforward Computation

    | Neuron    | Weights (from HL1) | Bias | Weighted Sum | Activation Output |
    | --------- | ------------------ | ---- | ------------ | ----------------- |
    | (h_{2,1}) |                    |      |              |                   |
    | (h_{2,2}) |                    |      |              |                   |

    ---

    ### Output Layer Computation

    | Weights (from HL2) | Bias | Weighted Sum | Final Output |
    | ------------------ | ---- | ------------ | ------------ |
    |                    |      |              |              |

    ---

    * Show all intermediate calculations clearly
    * Indicate where activation functions are applied
    * Briefly explain how this network differs from a single perceptron in terms of representational power

<!-- Formerly question 022.2 -->
??? homework "Weight Updates in a Multilayer Perceptron"
    episode: 3.5
    type: Calculation / Analysis

    **Background:**
    Training a multilayer perceptron requires propagating error backward through the network so that weights and biases in each layer can be updated. This process, known as backpropagation, is more complex than training a single perceptron because multiple layers contribute to the final output.

    **Instructions:**
    Using the **same network and values** from Problem 022.1, perform **one weight-update step** following the process shown in lecture.

    Prepare a short report that addresses the following.

    ### Output Error Calculation

    | Quantity                   | Value |
    | -------------------------- | ----- |
    | Target output              |       |
    | Predicted output           |       |
    | Error (target − predicted) |       |
    | Learning rate              |       |

    ---

    ### Output Layer Weight Updates

    | Weight      | Old Value | Delta | New Value |
    | ----------- | --------- | ----- | --------- |
    | (w_{out,1}) |           |       |           |
    | (w_{out,2}) |           |       |           |
    | Bias        |           |       |           |

    ---

    ### Hidden Layer 2 Weight Updates

    | Neuron    | Weight | Old Value | Delta | New Value |
    | --------- | ------ | --------- | ----- | --------- |
    | (h_{2,1}) |        |           |       |           |
    | (h_{2,2}) |        |           |       |           |
    | Bias      |        |           |       |           |

    ---

    ### Hidden Layer 1 Weight Updates

    | Neuron    | Weight | Old Value | Delta | New Value |
    | --------- | ------ | --------- | ----- | --------- |
    | (h_{1,1}) |        |           |       |           |
    | (h_{1,2}) |        |           |       |           |
    | Bias      |        |           |       |           |

    ---

    * Show how the error influences each layer
    * Briefly explain why errors must be propagated backward rather than updated directly

<!-- Formerly question 022.3 -->
??? homework "Model Complexity, Learning Speed, and Overparameterization"
    episode: 3.6
    type: Experiment

    **Background:**
    Neural network performance depends strongly on architectural choices such as the number of hidden layers and the number of neurons per layer. While increasing model complexity can make it easier to fit a dataset, it may also change how quickly the model learns. Because neural networks start with random initial weights, repeated training runs may produce different results even with the same architecture. TensorFlow Playground allows us to observe these effects visually.

    **Instructions:**
    Go to TensorFlow Playground:
    [https://playground.tensorflow.org](https://playground.tensorflow.org)

    For each of the four datasets (Doughnut, XOR, Linear, and Spiral), you will explore how model size affects both learning capability and learning speed.

    Prepare a short report that addresses the following.

    For each dataset, try your best to determine:

    1. The minimum number of hidden layers required to reach a final loss below 0.020
    2. The minimum total number of neurons required to reach a final loss below 0.020

    Record the configuration that achieved this threshold.

    | Dataset  | Min Hidden Layers | Min Total Neurons     | Final Loss | Notes |
    | -------- | ----------------- | --------------------- | ---------- | ----- |
    | Doughnut |                   |                       |            |       |
    | XOR      |                   |                       |            |       |
    | Linear   |                   |                       |            |       |
    | Spiral   |                   |                       |            |       |

    Include **screenshots** showing the loss and decision boundary for each dataset.

    ### Part B: Increasing Model Complexity

    For each dataset, increase both:

    * The number of hidden layers, and
    * The number of neurons per layer

    Run the model again and observe how learning behavior changes.

    | Dataset  | Layers Added | Neurons Added | Epochs to Reach Loss < 0.010 | Observations |
    | -------- | ------------ | ------------- | ---------------------------- | ------------ |
    | Doughnut |              |               |                              |              |
    | XOR      |              |               |                              |              |
    | Linear   |              |               |                              |              |
    | Spiral   |              |               |                              |              |


    ### Part C: Learning Speed and Reflection

    In your report, address the following questions:

    * When you added more layers and neurons, did the model reach low loss in more epochs or fewer epochs?
    * Did this behavior differ across datasets? Which datasets benefited the most from added complexity?
    * Explain how random initialization influenced your results

<!-- Formerly question 022.4 -->
??? homework "Hyperparameters and Learning Behavior in TensorFlow Playground"
    episode: 3.6
    type: Experiment

    **Background:**
    Neural network performance depends not only on architecture, but also on hyperparameters such as learning rate, activation function, training data ratio, noise, and batch size. These choices can significantly impact convergence, stability, and generalization.

    **Instructions:**
    Using TensorFlow Playground, start with a baseline configuration and change **one hyperparameter at a time**.

    Prepare a short report that addresses the following.

    ### Baseline Configuration

    | Parameter           | Value |
    | ------------------- | ----- |
    | Dataset             |       |
    | Hidden layers       |       |
    | Neurons per layer   |       |
    | Activation function |       |
    | Learning rate       |       |
    | Training data ratio |       |
    | Noise               |       |
    | Batch size          |       |

    ---

    ### Hyperparameter Experiments

    | Parameter Changed | Old Value | New Value | Effect on Learning Speed | Effect on Accuracy | Notes |
    | ----------------- | --------- | --------- | ------------------------ | ------------------ | ----- |
    |                   |           |           |                          |                    |       |
    |                   |           |           |                          |                    |       |
    |                   |           |           |                          |                    |       |
    |                   |           |           |                          |                    |       |

    ---

    ### Summary Reflection

    - Which parameter had the largest impact?     
    - Which settings caused instability?         
    - Which configuration performed best overall? 



<!-- Formerly question 023.1 -->
??? homework "Early Neural Networks and the Meaning of “Recognition”"
    episode: 3.7
    type: Opinion

    **Background:**
    One of the earliest practical successes of neural networks was handwritten digit recognition. Researchers in the 1980s framed this task not only as an engineering challenge, but as a way to study human perception, memory, and recognition. Understanding how early researchers described this problem helps clarify what they believed “intelligence” meant at the time.

    **Instructions:**
    Review the Bell Labs quotation and historical framing presented in the lecture regarding handwritten digit recognition.

    Prepare a short report that addresses the following:

    * What human cognitive ability early researchers believed neural networks were attempting to replicate
    * Why handwritten digit recognition was considered both a practical and theoretical problem
    * What assumptions researchers appeared to make about how humans recognize patterns
    * One way in which this historical view of AI differs from how AI is commonly discussed today

<!-- Formerly question 023.2 -->
??? homework "Designing an AI System Before Modern AI Tools"
    episode: 3.7
    type: Opinion

    **Background:**
    Before modern machine learning libraries and large datasets existed, AI systems had to be designed from first principles. Choices about data collection, labeling, and evaluation had a major impact on system performance and fairness.

    **Instructions:**
    Imagine you are tasked with building an automated mail-sorting system for the U.S. Postal Service using handwritten digit recognition, as described in the lecture.

    Prepare a short report that addresses the following:

    * How you would collect handwritten digit samples from the public
    * How you would decide what counts as a “correct” label for a digit
    * Two sources of bias that could enter the dataset during collection or labeling
    * One group of people whose handwriting might be poorly represented in your dataset and why

<!-- Formerly question 023.3 -->
??? homework "Where Can Intelligence Be Lost in the AI Pipeline?"
    episode: 3.8
    type: Opinion

    **Background:**
    The lecture presents digit recognition as a multi-step pipeline, moving from human handwriting to digital images, numerical values, training, and testing. At each step, information may be transformed or discarded.

    **Instructions:**
    Review the digit recognition pipeline presented in the lecture.

    Prepare a short report that addresses the following:

    * Identify two specific steps in the pipeline where information about the original handwriting may be lost
    * Describe what kind of information is lost or altered at each step
    * Explain whether this loss is acceptable or potentially harmful
    * Discuss how these losses might affect how “intelligent” the system appears to users

<!-- Formerly question 023.4 -->
??? homework "Understanding Trainable Parameters Without Code"
    episode: 3.8
    type: Calculation / Analysis

    **Background:**
    Neural networks learn by adjusting internal values called trainable parameters. These parameters determine how inputs are combined and transformed into outputs. The number of trainable parameters affects what a model can learn, how flexible it is, and how easily it may overfit.

    **Instructions:**
    Consider a neural network used for handwritten digit recognition that takes an image as input and produces a digit as output.

    Prepare a short report that addresses the following:

    * In your own words, what a “trainable parameter” is and what role it plays in learning
    * Why a model with too few parameters might struggle to recognize digits accurately
    * Why a model with too many parameters might appear to perform well but fail in real-world use
    * One analogy that helps explain trainable parameters to someone with no technical background
    * How many trainable parameters does the model we are using have? How did you calculate this?


<!-- Formerly question 024.1 -->
??? homework "Network Architecture and Learning Behaviour in Digit Recognition"
    episode: 3.10
    type: Experiment

    **Background:**
    Neural networks learn by adjusting internal parameters across layers of connected neurons. The number of hidden layers and the number of neurons in each layer affect both what the model can learn and how quickly it learns. In this lab, you will modify the architecture of a handwritten digit recognition model and observe how learning behavior changes.

    The model uses randomly initialized weights, so results may vary slightly between runs even when using the same architecture.

    **Instructions:**
    Open and run the provided notebook:

    [DigitRecognitionLab.ipynb](https://colab.research.google.com/drive/1mcGhSiEXrl_oUuF85GqW1pjmwXVsk08G?usp=sharing)

    Using the existing code, modify **only**:

    * The number of hidden layers, and
    * The number of neurons in each hidden layer
    * Number of Training Epochs

    Do not change the dataset, training procedure, or any other parameters (See the notes in the Notebook on how to modify the code).

    Prepare a short report that addresses the following.

    ---

    ### Part A: Architecture Exploration

    For at least **four different architectures**, record:

    | Hidden Layers | Neurons per Layer |  Total Parameters |Overall test accuracy   | Training Epochs | Notes |
    | ------------- | ----------------- | ----------------- | ---------------------- | --------------- | ----- |
    |               |                   |                   |                        |                 |       |
    |               |                   |                   |                        |                 |       |
    |               |                   |                   |                        |                 |       |
    |               |                   |                   |                        |                 |       |

    Include screenshots showing:

    * The network architecture
    * The final accuracy

    ---

    ### Reflection Questions

    In your report, answer the following:

    * Did increasing the number of layers and neurons reduce the number of epochs required to learn?
    * Did adding complexity always improve performance?
    * Why might a larger network learn faster—or slower—than a smaller one?
    * Why might you want to use a smaller network?

<!-- Formerly question 024.2 -->
??? homework "Testing the Model With Your Own Handwritten Digits"
    episode: 3.11
    type: Experiment

    **Background:**
    Handwritten digit recognition models are often trained on large datasets collected under controlled conditions. When tested on new handwriting styles, model performance may vary depending on stroke thickness, shape, spacing, and overall consistency.

    In this lab, you will test the trained model using your own handwritten digits and evaluate how well it generalizes.

    **Instructions:**
    Using the instructions provided in the notebook:

    1. Write the digits 0 through 9 on a blank sheet of paper
    2. Take clear photos or scans of each digit
    3. Crop each image so that only one digit is visible
    4. Upload the images to the notebook and run the prediction code (Make sure to follow the instructions in the Notebook on how to name the files correctly)

    Prepare a short report that addresses the following.

    ---

    ### Prediction Results

    Record whether the model correctly predicted each digit.

    | Digit | Model Prediction | Correct? (Yes/No) | Notes |
    | ----- | ---------------- | ----------------- | ----- |
    | 0     |                  |                   |       |
    | 1     |                  |                   |       |
    | 2     |                  |                   |       |
    | 3     |                  |                   |       |
    | 4     |                  |                   |       |
    | 5     |                  |                   |       |
    | 6     |                  |                   |       |
    | 7     |                  |                   |       |
    | 8     |                  |                   |       |
    | 9     |                  |                   |       |


    In your report, address the following questions:

    * Which digits were predicted correctly? Which were incorrect?
    * How does your handwriting differ from the digits in the training dataset?

    Include screenshots showing:

    * Your uploaded digit images
    * The model’s predictions
