<?php

echo "Trying to connect to database: engineering_admission<br>";

$conn = new mysqli(
    "localhost",
    "root",
    "",
    "engineering_admission",
    3307
);

if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

echo "Connected successfully!";
?>