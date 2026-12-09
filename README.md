# Sort-Analyzer
Bubble Sort and Merge Sort performance comparison using Python and Flask
# Sort Analyzer – O(n²) vs O(n log n) Sort Timer

## Project Overview

Sort Analyzer is a web-based application developed as a DSA II
microproject to compare the performance of Bubble Sort and
Merge Sort.

The application measures the actual execution time of both
sorting algorithms for different input sizes and demonstrates
the impact of algorithmic complexity on performance.

## Objectives

- Implement Bubble Sort and Merge Sort manually.
- Compare O(n²) and O(n log n) time complexities.
- Measure actual execution time for different input sizes.
- Understand the efficiency of sorting algorithms.
- Validate sorting algorithms using multiple test cases.
- Provide a user-friendly web interface.

## Features

- Random array generation.
- Bubble Sort and Merge Sort implementation.
- Real-time execution time measurement.
- Performance comparison table.
- Input sizes of 1,000, 10,000 and 100,000 elements.
- Original and sorted array preview.
- Speedup calculation.
- Time and space complexity table.
- Input validation and error handling.
- Clear previous comparison results.
- Pastel-coloured user interface.
- Eight automated test cases.

## Technology Stack

| Component | Technology |
|-----------|------------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Algorithms | Bubble Sort, Merge Sort |
| Time Measurement | time.perf_counter() |
| Testing | Python unittest |
| IDE | Visual Studio Code |
| Version Control | Git and GitHub |

## Algorithms Used

### Bubble Sort

Bubble Sort repeatedly compares adjacent elements and swaps
them if they are in the wrong order. This process continues
until the array is sorted.

The implementation uses an early stopping condition to avoid
unnecessary iterations when the array is already sorted.

### Merge Sort

Merge Sort uses the divide-and-conquer technique. It divides
the array into smaller subarrays, recursively sorts them,
and merges them to produce the final sorted array.

Both algorithms are implemented manually without using
built-in sorting functions.

## Complexity Analysis

| Complexity | Bubble Sort | Merge Sort |
|------------|-------------|------------|
| Best Case | O(n) | O(n log n) |
| Average Case | O(n²) | O(n log n) |
| Worst Case | O(n²) | O(n log n) |
| Auxiliary Space | O(1) | O(n) |
| Stability | Stable | Stable |

## Project Structure

```text
Sort-Analyzer/
├── app.py
├── algorithms.py
├── test_cases.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── screenshots/
```

## Installation and Execution

### Step 1: Clone the Repository

Clone this repository using its GitHub HTTPS URL.

```bash
git clone YOUR_REPOSITORY_URL
cd Sort-Analyzer
```

### Step 2: Install Dependencies

Make sure Python is installed on your system.

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open the Application

Open the following URL in your web browser:

http://127.0.0.1:5000

## How It Works

1. The user enters or selects an array size.
2. The application generates a random integer array.
3. Both algorithms receive identical copies of the array.
4. Bubble Sort and Merge Sort execute independently.
5. Execution time is measured using time.perf_counter().
6. The sorted outputs are compared for consistency.
7. Execution times and speedup are displayed in a table.
8. The original and sorted array previews are displayed.
9. The user can repeat the comparison for different sizes.

## Performance Measurement

The algorithms are evaluated using the following input sizes.

| Input Size | Bubble Sort | Merge Sort |
|------------|-------------|------------|
| 1,000 | To be measured | To be measured |
| 10,000 | To be measured | To be measured |
| 100,000 | To be measured | To be measured |

Execution times are measured in seconds and depend on the
hardware, input data and system workload.

Bubble Sort may take considerably longer for 100,000 elements
because of its quadratic time complexity.

## Test Cases

| Test Case | Input | Expected Output |
|-----------|-------|-----------------|
| Normal Array | [5,2,8,1] | [1,2,5,8] |
| Empty Array | [] | [] |
| Single Element | [7] | [7] |
| Duplicate Elements | [4,2,4,1] | [1,2,4,4] |
| Sorted Array | [1,2,3] | [1,2,3] |
| Reverse Sorted | [5,4,3,2] | [2,3,4,5] |
| Negative Numbers | [-3,2,-1] | [-3,-1,2] |
| Invalid Input | [1,"abc"] | TypeError |

### Run Test Cases

```bash
python test_cases.py
```

Expected output:

```text
Ran 8 tests
OK
```

## Applications

- Understanding data structures and algorithms.
- Algorithm performance benchmarking.
- Educational demonstrations.
- Comparing sorting techniques.
- Learning time and space complexity.

## Limitations

- Bubble Sort is inefficient for large datasets.
- Merge Sort requires additional memory.
- Execution time varies depending on system performance.
- The application currently supports up to 100,000 elements.

## Future Enhancements

- Add Quick Sort, Heap Sort and Insertion Sort.
- Add graphical performance comparisons.
- Add a terminal menu with an Exit option.
- Allow users to enter custom arrays.
- Export performance results as CSV or PDF.
- Add sorting animations.

## Conclusion

Sort Analyzer demonstrates the practical difference between
O(n²) and O(n log n) sorting algorithms.

Merge Sort is generally more efficient for large datasets,
while Bubble Sort is simpler to implement and understand.

The project helps students understand algorithm design,
performance measurement, complexity analysis and full-stack
application development.

## Project Information

- Project Name: Sort Analyzer
- Subject: Data Structures and Algorithms II
- Project Type: Microproject
- Programming Language: Python