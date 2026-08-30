import "../styles/landing.css";


import Navbar from "../components/Navbar";

import { Link } from "react-router-dom";




function Landing(){


return(

<div className="landing-page">



<Navbar />





{/* ================= HERO ================= */}



<section className="hero-section" id="home">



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

ESGFIN Insight helps manufacturing companies
measure ESG readiness, financial compliance,
performance ranking and improvement opportunities
through an integrated assessment framework.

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









{/* ================= STATS ================= */}



<section className="stats-section">



<div className="stat-box">


<h2>

50+

</h2>


<p>

Companies Assessed

</p>


</div>







<div className="stat-box">


<h2>

17

</h2>


<p>

ESG Indicators

</p>


</div>








<div className="stat-box">


<h2>

6

</h2>


<p>

Financial Ratios

</p>


</div>








<div className="stat-box">


<h2>

100%

</h2>


<p>

Audit Traceability

</p>


</div>





</section>









{/* ================= FEATURES ================= */}



<section 
id="features"
className="features-section"
>



<h2>

Powerful Assessment Engine

</h2>





<p className="section-text">

A complete platform combining ESG evaluation,
financial analysis and strategic intelligence.

</p>







<div className="feature-grid">





<div className="feature-card">


<div className="icon">

🌱

</div>



<h3>

ESG Assessment

</h3>



<p>

Environmental, Social and Governance readiness analysis.

</p>


</div>









<div className="feature-card">


<div className="icon">

📊

</div>



<h3>

Financial Compliance

</h3>



<p>

Financial ratios, scoring and benchmarking.

</p>


</div>









<div className="feature-card">


<div className="icon">

🤖

</div>



<h3>

AI Recommendations

</h3>



<p>

Smart improvement suggestions based on gaps.

</p>


</div>









<div className="feature-card">


<div className="icon">

🏆

</div>



<h3>

Ranking & Reports

</h3>



<p>

Company comparison and executive reporting.

</p>


</div>





</div>



</section>









{/* ================= WORKFLOW ================= */}



<section 
id="workflow"
className="workflow-section"
>



<h2>

How ESGFIN Insight Works

</h2>







<div className="workflow-container">



<div className="workflow-step">

<span>1</span>

Upload Documents

</div>



<div className="arrow">

→

</div>





<div className="workflow-step">

<span>2</span>

AI Processing

</div>





<div className="arrow">

→

</div>





<div className="workflow-step">

<span>3</span>

ESG Assessment

</div>





<div className="arrow">

→

</div>





<div className="workflow-step">

<span>4</span>

Financial Analysis

</div>





<div className="arrow">

→

</div>





<div className="workflow-step">

<span>5</span>

ESGFIN Score

</div>





<div className="arrow">

→

</div>





<div className="workflow-step">

<span>6</span>

Recommendations

</div>





</div>





</section>









{/* ================= FOOTER ================= */}



<footer className="footer">



<h3>

ESGFIN Insight

</h3>




<p>

Integrated Financial Compliance & ESG Readiness Assessment Platform

</p>



</footer>





</div>


);


}



export default Landing;