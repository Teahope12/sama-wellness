import React from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import Register from "./pages/auth/Register";
import EmailVerification from "./pages/auth/EmailVerification";

const App: React.FC = () => {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Register />} />
        <Route path="/verify-email" element={<EmailVerification />} />
      </Routes>
    </BrowserRouter>
  );
};

export default App;
