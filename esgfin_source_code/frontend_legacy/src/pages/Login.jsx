import { useState } from "react";

import { useNavigate } from "react-router-dom";

import { loginUser } from "../services/authService";

import { useAuth } from "../context/AuthContext";

import { normalizeRole } from "../utils/roleUtils";

import "../styles/login.css";




function Login(){



const navigate = useNavigate();


const { login } = useAuth();




const [email,setEmail] = useState("");

const [password,setPassword] = useState("");

const [error,setError] = useState("");

const [loading,setLoading] = useState(false);







const handleLogin = async(e)=>{


e.preventDefault();


setError("");

setLoading(true);



try{


const data = await loginUser(

    email,

    password

);





console.log(

    "LOGIN RESPONSE",

    data

);






login(data);





const role = normalizeRole(

    data.role

);





switch(role){



case "Admin":


navigate("/admin");


break;





case "Analyst":


navigate("/analyst");


break;





case "Company":


navigate("/company");


break;





case "Viewer":


navigate("/viewer");


break;





default:


setError(

"Invalid user role"

);



}




}

catch(error){


console.log(error);



setError(

error.response?.data?.detail ||

"Invalid email or password"

);



}

finally{


setLoading(false);


}



};







return(



<div className="login-page">






<div className="login-card">





<div className="login-header">



<h1>

ESGFIN Insight

</h1>



<p>

Integrated ESG & Financial Intelligence Platform

</p>



</div>







<form onSubmit={handleLogin}>





<input


type="email"

placeholder="Enter your email"

value={email}

onChange={(e)=>

setEmail(e.target.value)

}

required

/>







<input


type="password"

placeholder="Enter your password"

value={password}

onChange={(e)=>

setPassword(e.target.value)

}

required

/>








<button

type="submit"

disabled={loading}

>


{

loading

?

"Signing in..."

:

"Login"

}



</button>






</form>









{
error &&

<p className="error">

{error}

</p>

}








<p className="account-text">


Don't have an account?


<span

onClick={()=>navigate("/register")}

>


Create Account


</span>



</p>








</div>







</div>



);



}



export default Login;