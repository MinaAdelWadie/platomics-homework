from flask import Flask

app = Flask(__name__)

USAGE = """Number Base Converter API
Usage: GET /convert/<value>/<input-format>/<output-format>
Formats: dec, bin, hex
Example: /convert/255/dec/hex  → ff
         /convert/ff/hex/bin   → 11111111
"""

BASES = {"dec": 10, "bin": 2, "hex": 16}

@app.route("/convert/<value>/<input_fmt>/<output_fmt>")
def convert(value, input_fmt, output_fmt):
    if input_fmt not in BASES or output_fmt not in BASES:
        return "Error: Invalid format. Use dec, bin, or hex.\n", 400
    try:
        number = int(value, BASES[input_fmt])
    except ValueError:
        return f"Error: '{value}' is not valid {input_fmt}.\n", 400

    if output_fmt == "dec": result = str(number)
    elif output_fmt == "bin": result = bin(number)[2:]
    elif output_fmt == "hex": result = hex(number)[2:]

    return result + "\n"

@app.route("/health")
def health():
    return "OK\n"

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def usage(path):
    return USAGE, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)