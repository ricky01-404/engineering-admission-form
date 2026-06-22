<?php

include 'db.php';

$name = $_POST['full_name'];
$email = $_POST['email'];
$phone = $_POST['phone'];
$gender = $_POST['gender'];
$dob = $_POST['dob'];
$address = $_POST['address'];
$course = $_POST['course'];
$marks = $_POST['marks'];

$sql = "INSERT INTO applications
(full_name,email,phone,gender,dob,address,course,marks)
VALUES
('$name','$email','$phone','$gender','$dob','$address','$course','$marks')";

if($conn->query($sql))
{
    echo "
    <h2>Application Submitted Successfully!</h2>
    <a href='index.php'>Back to Form</a>
    ";
}
else
{
    echo "Error : " . $conn->error;
}

$conn->close();

?>