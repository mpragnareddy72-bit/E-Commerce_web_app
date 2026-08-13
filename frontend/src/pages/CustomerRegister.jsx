import { useState } from "react";
import "./CustomerRegister.css";
import api from "../api/axios"

function CustomerRegister() {
    const [firstname, setfirstname] = useState("")
    const [lastname, setlastname] = useState("")
    const [email, setemail] = useState("")
    const [mobile, setmobilenumber] = useState("")
    const [password , setpassword] = useState("")

    async function handlesubmit(e){
        e.preventDefault();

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
            alert("registration successfull");
        }
        catch(error){
            console.log("Error: ", error);
            console.log(error.response.data);
            if (error.response){
                alert(error.response.data.detail);
                console.log(error.response.data);
            }
            else {
               alert("Something went wrong") ;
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
          <input type="password"
          placeholder="Apple@12"
          value={password}
          onChange={(e)=> setpassword(e.target.value)}/>
        </div>

        <button type="submit">
          Register
        </button>
        <p>First Name : {firstname}</p>
        <p>Last Name : {lastname}</p>
        <p>Email : {email}</p>
        <p>Mobile Number : {mobile}</p>
        <p>Password : {password}</p>
      </form>
     
    </div>
  );

}
export default CustomerRegister;