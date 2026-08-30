import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";


import ChartCard from "../../components/ChartCard";


import {

getCompanyGapAnalysis,

getCompanyRecommendations

} from "../../services/companyService";







function Recommendations(){



const companyId = 1;
// Later replace with logged-in company id



const [gap,setGap]=useState(null);

const [recommendations,setRecommendations]=useState(null);


const [loading,setLoading]=useState(true);

const [message,setMessage]=useState("");









useEffect(()=>{


loadRecommendations();


},[]);









const loadRecommendations = async()=>{


try{


const [

gapData,

recommendationData

]=await Promise.all([



getCompanyGapAnalysis(

companyId

),



getCompanyRecommendations(

companyId

)



]);





setGap(gapData);


setRecommendations(recommendationData);



}

catch(error){


console.log(error);


setMessage(

"Unable to load recommendations"

);


}

finally{


setLoading(false);


}



};









if(loading){


return(


<DashboardLayout>


<h2>

Loading AI Recommendations...

</h2>


</DashboardLayout>


);


}









return(


<DashboardLayout>





<h1>

AI Recommendations

</h1>



<p>

AI generated improvement suggestions based on ESGFIN assessment

</p>









{

message &&

<p>

{message}

</p>

}









<ChartCard title="Gap Analysis">





{

gap ?


<div>


<h3>

Identified Gaps

</h3>



<p>

{

gap.analysis ||

gap.message ||

"No gaps identified"

}

</p>



</div>


:

<p>

No gap analysis available

</p>



}



</ChartCard>









<ChartCard title="Strategic Recommendations">





{

recommendations ?


<ul>


{

Array.isArray(recommendations)

?

recommendations.map(

(item,index)=>(


<li key={index}>

{item}

</li>


)

)

:

<li>

{

recommendations.message ||

"Recommendations generated"

}

</li>



}



</ul>


:


<p>

No recommendations available

</p>



}



</ChartCard>









<ChartCard title="Suggested Improvement Areas">





<ul>


<li>

Improve ESG readiness indicators

</li>


<li>

Strengthen financial compliance performance

</li>


<li>

Improve governance and sustainability practices

</li>


<li>

Monitor integrated ESGFIN score improvement

</li>


</ul>






</ChartCard>









</DashboardLayout>


);


}



export default Recommendations;