function KPICard({

    title,

    value,

    description,

    icon

}){


return(


<div className="kpi-card">



<div className="kpi-icon">

{icon}

</div>




<div>


<h3>

{title}

</h3>



<h1>

{value}

</h1>



<p>

{description}

</p>


</div>





</div>


);


}



export default KPICard;