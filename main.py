from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():

    candles = request.args.get("candles")
    chain = request.args.get("chain")
    balls = request.args.get("balls")

    return render_template(
        "index.html",
        candles=candles,
        chain=chain,
        balls=balls
    )


if __name__ == "__main__":
    app.run(debug=True)