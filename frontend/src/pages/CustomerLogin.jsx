import { useState } from "react";
import "./CustomerRegister.css";
import api from "../api/axios"
import { useNavigate } from "react-router-dom";


function CustomerLogin() {
    
    const [username, setUsername] = useState("");
    
    const [password , setpassword] = useState("");

    const[error,setError] = useState("");
    const[success, setSuccess] = useState("");

    const [showPassword, setShowPassword] = useState(false);
    const navigate = useNavigate();
    
    async function handlesubmit(e){
        e.preventDefault();
        setError("");
    setSuccess("");

    
   
    if (username.trim() === "") {
        setError("username cannot be empty");
        return;
    }
    if (/^\d+$/.test(username) && username.length !== 10) {
    setError("Mobile Number must be 10 digits");
    return;
    }
  

    if (password.trim() === "") {
        setError("Password cannot be empty");
        return;
    }
        const customerData = {
            username  : username,
            password : password
        };
        try{
            const response = await api.post("/customers/login", customerData);
            console.log("Success: ", response.data);
            setSuccess("Login Successful");

            

          localStorage.setItem("token", response.data.access_token);

          navigate("/products");
            setError("");
            
            setUsername("")
            setpassword("");
        }
        catch(error){
    console.log(error.response.data);

    

    if(error.response){
        const detail = error.response.data.detail;

        setError(detail);
    }else{
      setError("something went wrong");
    }
}
}

    
    
  return (
    <div className="login-container">
      <h1>Customer Login</h1>
       
      <form className="login containe" onSubmit={handlesubmit}>
        
        <div>
          <label>username</label>
          <input type="username"
          placeholder="apple@gmail.com or 9876543210" 
          value={username}
          onChange={(e) => setUsername(e.target.value)}/>
        </div>

        <div>
          <label>Password</label>
          <input type={showPassword ? "text" : "password"}
          placeholder="Apple@12"
          value={password}
          onChange={(e)=> setpassword(e.target.value)}
          
          />
          <button
            type="button"
            onClick={() => setShowPassword(!showPassword)}>
            Show
        </button>
        </div>

        <button type="submit">
          Login
        </button>
        <button type="button"
        onClick={() => navigate("/register")} >
          Register</button>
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
export default CustomerLogin;