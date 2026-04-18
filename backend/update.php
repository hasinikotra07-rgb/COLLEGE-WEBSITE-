<?php
include "db.php";

$type = $_POST['type'];
$id = $_POST['id'];
$name = $_POST['name'];

if ($type == "student") {
    $pin = $_POST['pin'];
    $branch = $_POST['branch'];
    $year = $_POST['year'];

    $sql = "UPDATE students SET
            name='$name', pin='$pin', branch='$branch', year='$year'
            WHERE id=$id";
}

if ($type == "faculty") {
    $dept = $_POST['department'];
    $sql = "UPDATE faculty SET
            name='$name', department='$dept'
            WHERE id=$id";
}

if ($type == "hod") {
    $dept = $_POST['department'];
    $sql = "UPDATE hod SET
            name='$name', department='$dept'
            WHERE id=$id";
}

mysqli_query($conn, $sql);
?>