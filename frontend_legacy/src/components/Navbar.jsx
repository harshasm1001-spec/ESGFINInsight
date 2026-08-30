import { Link } from "react-router-dom";


function Navbar(){


return(

<nav className="navbar">


<div className="logo">

ESGFIN
<span>
Insight
</span>

</div>




<div className="nav-links">


<a href="#features">
Features
</a>


<a href="#workflow">
Workflow
</a>


<a href="#about">
About
</a>



<Link to="/login">

Login

</Link>



</div>


</nav>

);


}


export default Navbar;