import React, { useState } from "react";

const Register: React.FC = () => {
  const [form, setForm] = useState({
    name: "",
    email: "",
    password: "",
    gender: "",
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-[#F9F7F4]">
      <div
        className="
          w-full max-w-2xl rounded-2xl shadow-md p-10

          /* FULL GRADIENT BACKGROUND LIKE FIGMA */
          bg-linear-to-b
          from-[#F5BDA6]
          via-[#F5BDA6]/10
          to-[#A7CDA9]/20
        "
      >
        <h1 className="text-center text-2xl font-semibold text-[#1E1E1E] mt-4">
          Welcome SAMA!
        </h1>

        <p className="text-center text-sm text-[#808080] mt-1">
          Your journey to balanced wellness begins here
        </p>

        {/* FORM GRID */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mt-10">

          {/* Name */}
          <div>
            <label className="text-[#1E1E1E] text-sm">What should we call you?</label>
            <input
              name="name"
              value={form.name}
              onChange={handleChange}
              type="text"
              placeholder="Enter Your Name"
              className="
                w-full mt-2 px-4 py-3 rounded-full
                bg-[#E6E6E6]
                placeholder:text-[#808080]
                text-[#1E1E1E]
                border border-[#DADADA]
                focus:outline-none focus:ring-0
              "
            />
          </div>

          {/* Email */}
          <div>
            <label className="text-[#1E1E1E] text-sm">Your Email id</label>
            <input
              name="email"
              value={form.email}
              onChange={handleChange}
              type="email"
              placeholder="Enter Your Email"
              className="
                w-full mt-2 px-4 py-3 rounded-full
                bg-[#E6E6E6]
                placeholder:text-[#808080]
                text-[#1E1E1E]
                border border-[#DADADA]
                focus:outline-none focus:ring-0
              "
            />
          </div>

          {/* Password */}
          <div>
            <label className="text-[#1E1E1E] text-sm">Password</label>
            <input
              name="password"
              value={form.password}
              onChange={handleChange}
              type="password"
              placeholder="Enter Your Password"
              className="
                w-full mt-2 px-4 py-3 rounded-full
                bg-[#E6E6E6]
                placeholder:text-[#808080]
                text-[#1E1E1E]
                border border-[#DADADA]
                focus:outline-none focus:ring-0
              "
            />
          </div>

          {/* Gender */}
          <div>
            <label className="text-[#1E1E1E] text-sm">Gender</label>
            <input
              name="gender"
              value={form.gender}
              onChange={handleChange}
              type="text"
              placeholder="Enter Your Gender"
              className="
                w-full mt-2 px-4 py-3 rounded-full
                bg-[#E6E6E6]
                placeholder:text-[#808080]
                text-[#1E1E1E]
                border border-[#DADADA]
                focus:outline-none focus:ring-0
              "
            />
          </div>

        </div>

        {/* Continue Button */}
        <div className="mt-10 flex justify-center">
          <button
            className="
              px-10 py-3 rounded-full
              bg-[#B1C5B2] text-white text-lg
              hover:bg-[#9DB7A0]
              transition
            "
          >
            Continue
          </button>
        </div>

      </div>
    </div>
  );
};

export default Register;
