function ScoreCard({

    title,

    score,

    description,

    icon

}){


return(


<div className="score-card">



<div className="kpi-icon">

{icon}

</div>





<h3>

{title}

</h3>





<div className="score-value">


{

score !== null && score !== undefined

?

Number(score).toFixed(2)

:

"--"

}



</div>





<p>

{description}

</p>





</div>


);


}



export default ScoreCard;