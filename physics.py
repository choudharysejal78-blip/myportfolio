!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Newton Rings Experiment</title>

<style>

    body {

        font-family: Arial, sans-serif;

        margin: 0;

        background: #f4f6f9;

        color: #333;

    }

    header {

        background: #2c3e50;

        color: white;

        padding: 20 px;

        text-align: center;

    }

    nav {

        background: #34495e;

        padding: 10px;

        text-align: center;

    }

    nav a {

        color: white;

        margin: 10px;

        text-decoration: none;

        font-weight: bold;

    }

    nav a:hover {

        color: #f1c40f;

    }

    section {

        padding: 20px;

        margin: 20px;

        background: white;

        border-radius: 10px;

        box-shadow: 0 2px 5px rgba(0,0,0,0.1);

    }

    h2 {

        color: #2c3e50;

    }

    table {

        width: 100%;

        border-collapse: collapse;

        margin-top: 10px;

    }

    table, th, td {

        border: 1px solid #ccc;

    }

    th, td {

        padding: 10px;

        text-align: center;

    }

    th {

        background: #3498db;

        color: white;

    }

    button {

        background: #27ae60;

        color: white;

        padding: 10px;

        border: none;

        border-radius: 5px;

        cursor: pointer;

    }

    button:hover {

        background: #219150;

    }

    footer {

        text-align: center;

        padding: 10px;

        background: #2c3e50;

        color: white;

    }

</style>

</head>

<body>

<header>

    <h1>Physics Lab Experiment</h1>

    <h3>Newton's Rings (Radius of Curvature)</h3>

</header>

<nav>

    <a href="#aim">Aim</a>

    <a href="#theory">Theory</a>

    <a href="#procedure">Procedure</a>

    <a href="#calculation">Calculation</a>

</nav>

<section id="aim">

    <h2>Aim</h2>

    <p>To determine the radius of curvature of a plano-convex lens using Newton’s rings.</p>

</section>

<section id="theory">

    <h2>Theory</h2>

    <p>

        Newton’s rings are circular interference fringes formed due to the interference of light

        between a convex lens and a glass plate. The diameter of rings depends on wavelength,

        refractive index, and radius of curvature.

    </p>

    <p><b>Formula:</b></p>

    <p>D² = 4nλR</p>

</section>

<section id="procedure">

    <h2>Procedure</h2>

    <ul>

        <li>Arrange the apparatus properly.</li>

        <li>Focus the microscope on rings.</li>

        <li>Measure diameters of dark rings.</li>

        <li>Record left and right readings.</li>

        <li>Calculate diameter and plot graph.</li>

    </ul>

</section>

<section id="calculation">

    <h2>Observation Table</h2>

    <table>

        <tr>

            <th>Ring No.</th>

            <th>Left Reading (cm)</th>

            <th>Right Reading (cm)</th>

            <th>Diameter D (cm)</th>

            <th>D²</th>

        </tr>

        <tr>

            <td>1</td>

            <td><input type="number" id="l1"></td>

            <td><input type="number" id="r1"></td>

            <td id="d1"></td>

            <td id="ds1"></td>

        </tr>

        <tr>

            <td>2</td>

            <td><input type="number" id="l2"></td>

            <td><input type="number" id="r2"></td>

            <td id="d2"></td>

            <td id="ds2"></td>

        </tr>

    </table>

    <br>

    <button onclick="calculate()">Calculate</button>

</section>

<footer>

    <p>Physics Lab Project | Newton's Rings</p>

</footer>

<script>

function calculate() {

    for (let i = 1; i <= 2; i++) {

        let left = parseFloat(document.getElementById("l" + i).value);

        let right = parseFloat(document.getElementById("r" + i).value);

        if (!isNaN(left) && !isNaN(right)) {

            let d = Math.abs(right - left);

            let ds = d * d;

            document.getElementById("d" + i).innerHTML = d.toFixed(2);

            document.getElementById("ds" + i).innerHTML = ds.toFixed(2);

        }

    }

}

</script>

</body>

</html>