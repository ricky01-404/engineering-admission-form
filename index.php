<!DOCTYPE html>
<html>
<head>
    <title>Engineering Admission Form</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

<div class="container">

    <h2>Engineering College Application Form</h2>

    <form action="submit.php" method="POST">

        <label>Full Name</label>
        <input type="text" name="full_name" required>

        <label>Email</label>
        <input type="email" name="email" required>

        <label>Phone Number</label>
        <input type="text" name="phone" required>

        <label>Gender</label>
        <select name="gender">
            <option>Male</option>
            <option>Female</option>
            <option>Other</option>
        </select>

        <label>Date of Birth</label>
        <input type="date" name="dob">

        <label>Address</label>
        <textarea name="address"></textarea>

        <label>Engineering Branch</label>
        <select name="course">
            <option>Computer Science Engineering</option>
            <option>Artificial Intelligence</option>
            <option>Mechanical Engineering</option>
            <option>Civil Engineering</option>
            <option>Electronics Engineering</option>
        </select>

        <label>Intermediate Percentage</label>
        <input type="number" step="0.01" name="marks">

        <button type="submit">Submit Application</button>

    </form>

</div>

</body>
</html>