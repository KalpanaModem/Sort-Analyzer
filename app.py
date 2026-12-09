from flask import Flask, render_template, request, jsonify
from algorithms import (
    bubble_sort,
    merge_sort,
    generate_array,
    measure_time
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/compare", methods=["POST"])
def compare():
    try:
        n = int(request.json["size"])

        if n <= 0 or n > 100000:
            return jsonify({
                "error": "Enter a size between 1 and 100000"
            }), 400

        arr = generate_array(n)

        bubble_result, bubble_time = measure_time(
            bubble_sort, arr
        )

        merge_result, merge_time = measure_time(
            merge_sort, arr
        )

        return jsonify({
            "size": n,
            "original": arr[:20],
            "sorted": merge_result[:20],
            "bubble_time": round(bubble_time, 9),
            "merge_time": round(merge_time, 9),
            "correct": bubble_result == merge_result,
            "speedup": round(bubble_time / merge_time, 2)
            if merge_time > 0 else 0
        })

    except (ValueError, TypeError, KeyError):
        return jsonify({"error": "Invalid input"}), 400


if __name__ == "__main__":
    app.run(debug=True)