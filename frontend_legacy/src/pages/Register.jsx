import { useState } from "react";

import { useNavigate } from "react-router-dom";

import { registerUser } from "../services/authService";

import { normalizeRole } from "../utils/roleUtils";

import "../styles/register.css";




function Register(){


const navigate = useNavigate();



const [formData,setFormData] = useState({

    full_name:"",

    email:"",

    password:"",

    role:"Company"

});



const [error,setError] = useState("");

const [success,setSuccess] = useState("");





const handleChange=(e)=>{


setFormData({

    ...formData,

    [e.target.name]:

    e.target.value

});


};







const handleRegister = async(e)=>{


e.preventDefault();


setError("");

setSuccess("");



try{


await registerUser({


    full_name:

    formData.full_name,


    email:

    formData.email,


    password:

    formData.password,


    role:

    normalizeRole(
        formData.role
    )


});




setSuccess(

"Account created successfully. Redirecting to login..."

);




setTimeout(()=>{


navigate("/login");


},1500);




}

catch(error){


console.log(error);



setError(

error.response?.data?.detail ||

"Registration failed"

);


}


};






return(


<div className="register-page">



<div className="register-card">



<div className="register-header">


<h1>

ESGFIN Insight

</h1>


<p>

Create your platform account

</p>


</div>






<form onSubmit={handleRegister}>



<input


type="text"

name="full_name"

placeholder="Full Name"

value={formData.full_name}

onChange={handleChange}

required

/>






<input


type="email"

name="email"

placeholder="Email Address"

value={formData.email}

onChange={handleChange}

required

/>






<input


type="password"

name="password"

placeholder="Password"

value={formData.password}

onChange={handleChange}

required

/>







<select


name="role"

value={formData.role}

onChange={handleChange}


>



<option value="Admin">

Admin

</option>


<option value="Analyst">

Analyst

</option>


<option value="Company">

Company

</option>


<option value="Viewer">

Viewer

</option>



</select>








<button type="submit">


Create Account


</button>





</form>







{
success &&

<p className="success">

{success}

</p>

}




{
error &&

<p className="error">

{error}

</p>

}







<p className="account-text">


Already have an account?


<span

onClick={()=>navigate("/login")}

>

Login

</span>



</p>







</div>


</div>


);


}



export default Register;