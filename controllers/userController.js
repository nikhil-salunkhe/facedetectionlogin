const User = require("../models/User");
const axios = require("axios");
const fs = require("fs");
const FormData = require("form-data");

exports.register = async (req, res) => {
  const { name, email, password } = req.body;
  const image = req.file;

  const formData = new FormData();
  formData.append("name", email);
  formData.append("image", fs.createReadStream(image.path));

  await axios.post("http://localhost:5001/register-face", formData, {
    headers: formData.getHeaders()
  });

  const user = await User.create({
    name, email, password, faceImage: image.filename
  });

  res.json({ message: "Registered", user });
};

exports.loginFace = async (req, res) => {
  const image = req.file;

  const formData = new FormData();
  formData.append("image", fs.createReadStream(image.path));

  const response = await axios.post("http://localhost:5001/login-face", formData, {
    headers: formData.getHeaders()
  });

  if (response.data.match) {
    const user = await User.findOne({ email: response.data.user });
    return res.json({ login: true, user });
  }

  res.json({ login: false });
};
