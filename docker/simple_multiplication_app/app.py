from decimal import Decimal, InvalidOperation, ROUND_HALF_EVEN
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Safety / resource limits
MAX_UPTO = 200  # avoid very large tables that could DoS the server

TEMPLATE = """
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Multiplication Table</title>
  <style>
    body { font-family: Arial, Helvetica, sans-serif; margin: 2rem; }
    input[type="number"], input[type="text"] { width: 8rem; }
    table { border-collapse: collapse; margin-top: 1rem; }
    td, th { border: 1px solid #ccc; padding: 0.4rem 0.6rem; text-align: right;}
    caption { caption-side: top; text-align: left; margin-bottom: .5rem; font-weight: bold; }
    .muted { color: #666; font-size: 0.9rem; }
    .error { color: darkred; }
  </style>
</head>
<body>
  <h1>Multiplication Table</h1>

  <form method="post" action="/">
    <!-- use text for number because HTML number input is locale-sensitive and inconsistent.
         step="any" makes it easier for decimal input on many browsers -->
    <label>Number:
      <input name="number" type="text" inputmode="decimal" value="{{ number|default('') }}" required>
    </label>

    <label style="margin-left:1rem">Up to:
      <input name="upto" type="number" min="1" max="{{ max_upto }}" value="{{ upto|default(10) }}">
    </label>

    <button type="submit">Show</button>
    <div class="muted">Max rows allowed: {{ max_upto }}</div>
  </form>

  {% if error %}
    <p class="error">{{ error }}</p>
  {% endif %}

  {% if table %}
    <table>
      <caption>{{ caption }}</caption>
      <thead><tr><th style="text-align:left">n</th><th style="text-align:left">Result</th></tr></thead>
      <tbody>
      {% for n, prod in table %}
        <tr><td style="text-align:left">{{ n }}</td><td style="text-align:left">{{ prod }}</td></tr>
      {% endfor %}
      </tbody>
    </table>
  {% endif %}
</body>
</html>
"""

def fmt_decimal(d: Decimal) -> str:
    """
    Format Decimal in a readable way:
    - show integers without .0
    - show finite decimals without trailing zeros
    - avoid scientific notation
    """
    # normalize to remove exponent, then use 'f' to avoid scientific notation
    # but Decimal.normalize() may produce exponent if there are trailing zeros,
    # so format with 'f' and strip trailing zeros/dot.
    s = format(d.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s

@app.route("/", methods=["GET", "POST"])
def index():
    number = ""
    upto = 10
    error = None
    table = None
    caption = ""

    if request.method == "POST":
        number = request.form.get("number", "").strip()
        upto_raw = request.form.get("upto", "").strip()

        # Default upto if empty
        if upto_raw == "":
            upto_raw = "10"

        try:
            # Parse numeric base using Decimal for exactness
            base = Decimal(number)
        except (InvalidOperation, ValueError):
            error = "Please enter a valid number (e.g. 3, 2.5, -1.2)."
            return render_template_string(TEMPLATE,
                                          number=number, upto=upto, table=table,
                                          error=error, caption=caption, max_upto=MAX_UPTO)

        try:
            upto_val = int(upto_raw)
        except ValueError:
            error = "Please enter an integer for 'Up to'."
            return render_template_string(TEMPLATE,
                                          number=number, upto=upto, table=table,
                                          error=error, caption=caption, max_upto=MAX_UPTO)

        if upto_val < 1:
            error = "'Up to' must be >= 1."
            return render_template_string(TEMPLATE,
                                          number=number, upto=upto, table=table,
                                          error=error, caption=caption, max_upto=MAX_UPTO)

        if upto_val > MAX_UPTO:
            error = f"'Up to' is too large (max allowed is {MAX_UPTO})."
            return render_template_string(TEMPLATE,
                                          number=number, upto=upto, table=table,
                                          error=error, caption=caption, max_upto=MAX_UPTO)

        upto = upto_val

        # build table using Decimal arithmetic
        rows = []
        for n in range(1, upto + 1):
            prod = (base * Decimal(n)).quantize(Decimal("0.0000000001"), rounding=ROUND_HALF_EVEN)
            # quantize limits phantom floating tails; fmt_decimal will strip trailing zeros
            rows.append((n, fmt_decimal(prod)))

        table = rows
        caption = f"{fmt_decimal(base)} × 1..{upto}"

    return render_template_string(TEMPLATE,
                                  number=number, upto=upto, table=table,
                                  error=error, caption=caption, max_upto=MAX_UPTO)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)