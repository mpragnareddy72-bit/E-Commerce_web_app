import { BrowserRouter, Routes, Route } from "react-router-dom";

import CustomerRegister from "./pages/CustomerRegister";
import CustomerLogin from "./pages/CustomerLogin";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/register" element={<CustomerRegister />} />
        <Route path="/login" element={<CustomerLogin />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;