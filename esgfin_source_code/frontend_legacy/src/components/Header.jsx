import { useAuth } from "../context/AuthContext";

import "../styles/dashboard.css";





function Header(){


const {user}=useAuth();





return(


<header className="dashboard-header">



<div>


<h3>

ESGFIN Insight

</h3>


<p>

Integrated ESG & Financial Intelligence Platform

</p>


</div>








<div className="user-info">


<span>

{

user?.role || "User"

}

</span>


</div>





</header>


);


}



export default Header;