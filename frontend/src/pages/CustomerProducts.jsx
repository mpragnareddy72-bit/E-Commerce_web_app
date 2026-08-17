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
            const response = await api.get("/customer/products");
            console.log(response.data[0]);
            console.log("PRODUCT DATA:", response.data);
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
            <div  key = {product.product_id}>
                <div>{product.product_name}</div>
            
                <div> {product.price} </div>
            
                 {product.images.length > 0 && (
            <img
                src={`http://127.0.0.1:8000/${product.images[0].image_url.replaceAll("\\", "/")}`}
                alt={product.product_name}
                width="200"
            />
        )}
            </div>
        ))}
</div>
         );
            
            
            
   

}
export default CustomerProducts;

    
  
