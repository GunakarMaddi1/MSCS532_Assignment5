Assignment 5: Quicksort Algorithm: Implementation, Analysis, and Randomization

This repository contains the code and report for Assignment 5.

The work focuses on implementing and analyzing two versions of the Quicksort algorithm:

Deterministic Quicksort using the first element as pivot.
Randomized Quicksort where the pivot is selected uniformly at random from the subarray.

The project also includes empirical performance comparison across different input distributions to observe best-case, average-case, and worst-case behavior.

Repository Contents

quicksort.py
Includes recursive implementations of Deterministic Quicksort (first-element pivot) and Randomized Quicksort.
Also includes dataset generation, runtime measurements, and a bar chart comparison across Random, Sorted, Reverse-Sorted, and Repeated inputs.

Gunakar_Maddi_Assignment_5.docx
Written report containing theoretical analysis, recurrence relations, empirical results, and discussion aligned with CLRS.

How to Run Using Google Colab (Paste and Run Method)

Open Google Colab and click New Notebook.

Copy the complete code from quicksort.py.

Paste it into a single code cell in Colab.

Click the Run (Play) button.

Expected Result

The notebook prints average execution time results for Deterministic and Randomized Quicksort on the following input types:

Random input
Sorted input
Reverse-Sorted input
Repeated elements

A bar chart is displayed showing the performance comparison between deterministic and randomized pivot selection. The results demonstrate how pivot choice impacts partition balance and overall time complexity behavior.