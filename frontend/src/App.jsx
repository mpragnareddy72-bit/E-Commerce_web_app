import { BrowserRouter, Routes, Route } from "react-router-dom";

import CustomerRegister from "./pages/CustomerRegister";
import CustomerLogin from "./pages/CustomerLogin";
import CustomerProducts from "./pages/CustomerProducts";
function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/register" element={<CustomerRegister />} />
        <Route path="/login" element={<CustomerLogin />} />
        <Route path="/customer/products" element = {<CustomerProducts/>} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;