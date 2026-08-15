import { useState } from "react";
import "./CustomerRegister.css";
import api from "../api/axios"
import {useNavigate } from "react-router-dom";
import { useEffect } from "react";

function CustomerProducts() {
    const [products, setproductsname] = useState([]);
    useEffect(() => {product_get();}, []);

    const navigate = useNavigate();
    
    async function product_get() {
        
    
    try{
            const response = await api.get("/products");
            console.log(response.data[0]);
            setproductsname(response.data)
           
        }
    
        catch(error){
    console.log(error.response.data);

   
    }

}
 console.log(products);

    return(
    <div>
            <h1>PRODUCTS PAGE</h1>
        
    
        {products.map((product) => (
            <div>
                <div>{product.product_name}</div>
            
                <div> {product.price} </div>
            
                 {product.image}
            </div>
        ))}
</div>
         );
            
            
            
   

}
export default CustomerProducts;

    
  
