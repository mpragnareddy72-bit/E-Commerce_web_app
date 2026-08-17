import { useState } from "react";
import "./CustomerRegister.css";
import api from "../api/axios"
import {useNavigate } from "react-router-dom";

function CustomerRegister() {
    const [firstname, setfirstname] = useState("");
    const [lastname, setlastname] = useState("");
    const [email, setemail] = useState("");
    const [mobile, setmobilenumber] = useState("");
    const [password , setpassword] = useState("");

    const[error,setError] = useState("");
    const[success, setSuccess] = useState("");

    const [showPassword, setShowPassword] = useState(false);

    const navigate = useNavigate();
    
    async function handlesubmit(e){
        e.preventDefault();
        setError("");
    setSuccess("");

    if (firstname.trim() === "") {
        setError("First Name cannot be empty");
        return;
    }

    if (lastname.trim() === "") {
        setError("Last Name cannot be empty");
        return;
    }

    if (email.trim() === "") {
        setError("Email cannot be empty");
        return;
    }

    if (mobile.trim() === "") {
        setError("Mobile Number cannot be empty");
        return;
    }
    if (mobile.length !== 10) {
    setError("Mobile Number must be 10 digits");
    return;
    }

    if (password.trim() === "") {
        setError("Password cannot be empty");
        return;
    }
        const customerData = {
            first_name :firstname,
            last_name : lastname,
            email : email,
            phone_number : mobile,
            password : password
        };
    try{
            const response = await api.post("/customers/register", customerData);
            console.log("Success: ", response.data);
            setSuccess("Registration successful");
            setError("");
            setfirstname("");
            setlastname("");
            setemail("");
            setmobilenumber("");
            setpassword("");
           navigate("/login")

        }
        catch(error){
    console.log(error.response.data);

    if(error.response){
        const detail = error.response.data.detail;

        if(Array.isArray(detail)){
            setError(detail[0].msg);
        }
        else{
            setError(detail);
        }
    }else{
      setError("something went wrong");
    }
}
}

    
    
  return (
    <div className="register-container">
      <h1>Customer Register</h1>
       
      <form className="register-form" onSubmit={handlesubmit}>
        <div>
          <label>First Name</label>
          <input type="text" 
          placeholder="Rana"
          value={firstname}
          onChange = {(e) => setfirstname(e.target.value)}/>
        </div>

        <div>
          <label>Last Name</label>
          <input type="text"
          placeholder="Daggupati" 
          value={lastname}
          onChange={(e)=> setlastname(e.target.value)}/>
        </div>

        <div>
          <label>Email</label>
          <input type="email"
          placeholder="apple@gmail.com" 
          value={email}
          onChange={(e) => setemail(e.target.value)}/>
        </div>

        <div>
          <label>Mobile Number</label>
          <input type="text" 
          placeholder="9876543210"
          value={mobile}
          onChange={(e) => setmobilenumber(e.target.value)}/>
        </div>

        <div>
          <label>Password</label>
          <input
          type={showPassword ? "text" : "password"}
          placeholder="Apple@12"
          value={password}
          onChange={(e)=> setpassword(e.target.value)}
          
          />
          
        <button
    type="button"
    onClick={() => setShowPassword(!showPassword)}>
    {showPassword ? "Hide" : "Show"}
</button>
        </div>

        <button type="submit">
          Register
        </button>
        {success && (
                    <p className="success-message">
                        {success}
                    </p>
                )}

        {error && (
                    <p className="error-message">
                        {error}
                    </p>
                )}
      </form>
     
    </div>
  );

}
export default CustomerRegister;

