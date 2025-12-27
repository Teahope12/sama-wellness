import React from "react";
import { useNavigate, useLocation } from "react-router-dom";

const EmailVerification: React.FC = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const email =
    (location.state as { email?: string })?.email || "email@example.com";

  return (
    <div className="min-h-screen flex items-center justify-center bg-[#F9F7F4]">
      <div
        className="
          w-full max-w-xl rounded-2xl shadow-md p-10 relative

          /* FULL CARD GRADIENT */
          bg-linear-to-b
          from-[#F5BDA6]
          via-[#F5BDA6]/10
          to-[#A7CDA9]/20
        "
      >
        {/* Back Button */}
        <button
          onClick={() => navigate(-1)}
          className="absolute left-6 top-6 text-2xl text-[#1E1E1E]"
        >
          ←
        </button>

        <h2 className="text-center text-2xl font-semibold text-[#1E1E1E] mt-12">
          Check your inbox 📩
        </h2>

        <p className="text-center mt-4 text-[#1E1E1E] leading-relaxed text-base">
          We sent a magic link to{" "}
          <span className="font-semibold">{email}</span>
          <br />
          Click the link to verify and continue your wellness journey
        </p>

        <div className="mt-8 flex justify-center">
          <button
            className="
              px-12 py-3 rounded-full
              bg-[#D68A6A] text-white text-lg
              hover:bg-[#c47a5d]
              transition
            "
          >
            Resend Email
          </button>
        </div>

        <p className="text-center text-[#808080] mt-4 cursor-pointer hover:underline">
          Use a different email
        </p>
      </div>
    </div>
  );
};

export default EmailVerification;
