import { Link } from "react-router-dom";


function Hero(){


return(

<section className="hero-section">


<div className="hero-left">



<div className="badge">

AI Powered ESG + Financial Intelligence

</div>




<h1>

Integrated ESG &

<span>

 Financial Intelligence

</span>

 Platform

</h1>





<p>

AI-powered ESG readiness and financial compliance
assessment framework for manufacturing companies.
Measure sustainability performance, financial health,
and integrated ESGFIN intelligence in one platform.

</p>





<div className="hero-actions">



<Link to="/login">


<button className="primary-btn">

Get Started

</button>


</Link>





<a href="#features">


<button className="outline-btn">

Explore Platform

</button>


</a>



</div>




</div>








<div className="score-card">



<div className="score-header">

ESGFIN SCORE

</div>





<h2>

86.5

</h2>





<div className="performance">

Very Good Performance

</div>







<div className="score-details">



<div>

<strong>

90%

</strong>


<br/>

ESG Score

</div>







<div>

<strong>

83%

</strong>


<br/>

Financial

</div>



</div>





</div>






</section>


);


}



export default Hero;