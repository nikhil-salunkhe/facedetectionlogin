const express = require("express");
const multer = require("multer");
const { register, loginFace } = require("../controllers/userController");

const upload = multer({ dest: "uploads/faces" });
const router = express.Router();

router.post("/register", upload.single("image"), register);
router.post("/login-face", upload.single("image"), loginFace);

module.exports = router;
