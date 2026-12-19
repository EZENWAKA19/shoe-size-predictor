# Shoe Size Predictor

A beginner-friendly Python project that estimates approximate European (EU)
shoe sizes from foot-length measurements in centimetres.

## Project Overview

This project demonstrates a modular Python prediction system with input
validation, automated testing, CSV output, and data visualisation.

The predictor uses a simplified mathematical formula. Its results are
educational estimates, not official manufacturer sizing.

## Prediction Method

EU shoe size = round((foot length in cm + 1.5) * 1.5)

Accepted foot-length range: 15–35 cm.

Actual shoe sizing varies between manufacturers. Always check the relevant
brand's size chart.

## Technologies

- Python
- Pandas
- Matplotlib
- unittest (Python standard library)

## Project Structure

    shoe-size-predictor/
    ├── notebooks/
    ├── results/
    │   ├── shoe_size_predictions.csv
    │   └── shoe_size_prediction_graph.png
    ├── src/
    │   ├── __init__.py
    │   └── predictor.py
    ├── tests/
    │   └── test_predictor.py
    ├── README.md
    └── requirements.txt

## How to Use

    from src.predictor import predict_shoe_size

    estimated_size = predict_shoe_size(25)
    print(estimated_size)

## Run Automated Tests

From the project root directory:

    python -m unittest discover -s tests -p "test_*.py" -v

## Results

Sample predictions and the generated graph are available in the results
directory.

Six automated unit tests have passed successfully.

## Project Limitations

- The prediction formula is a simplified approximation.
- Different brands may use different sizing standards.
- The project does not account for foot width or individual shoe design.
- It is not a substitute for manufacturer sizing charts.

## Author

EZENWAKA19
