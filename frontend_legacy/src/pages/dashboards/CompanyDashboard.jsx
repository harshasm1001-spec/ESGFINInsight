import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";


import KPICard from "../../components/KPICard";

import ChartCard from "../../components/ChartCard";



import {

getCompanyDashboard

} from "../../services/companyService";








function CompanyDashboard(){



const [dashboard,setDashboard]=useState(null);


const [loading,setLoading]=useState(true);


const [message,setMessage]=useState("");







// Temporary company id
// Later connect with logged-in company user

const companyId = 1;









useEffect(()=>{


loadDashboard();


},[]);









const loadDashboard = async()=>{


try{


const data = await getCompanyDashboard(

companyId

);



setDashboard(data);



}

catch(error){


console.log(error);



setMessage(

"Unable to load company dashboard"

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

Loading Company Dashboard...

</h2>


</DashboardLayout>


);


}









return(


<DashboardLayout>





<h1>

Company Dashboard

</h1>



<p>

View your ESGFIN assessment performance

</p>









{

message &&

<p>

{message}

</p>

}









{

dashboard &&


<div className="kpi-grid">







<KPICard


title="ESG Score"


value={

dashboard.esg_score ||

0

}


description="ESG Readiness"


icon="🌱"


/>









<KPICard


title="Financial Score"


value={

dashboard.financial_score ||

0

}


description="Financial Compliance"


icon="💰"


/>









<KPICard


title="Integrated ESGFIN"


value={

dashboard.integrated_score ||

dashboard.integrated_esgfin_score ||

dashboard.score ||

0

}


description="Overall Performance"


icon="⭐"


/>









<KPICard


title="Status"


value={

dashboard.status ||

dashboard.performance_category ||

"Pending"

}


description="Assessment Status"


icon="📌"


/>








</div>


}












<ChartCard title="Company Actions">





<div className="score-grid">







<div className="score-card">


<h3>

📊 My Scores

</h3>


<p>

View ESG, Financial and Integrated scores

</p>


</div>









<div className="score-card">


<h3>

🔍 AI Recommendations

</h3>


<p>

View improvement suggestions

</p>


</div>









<div className="score-card">


<h3>

📄 Reports

</h3>


<p>

Download assessment reports

</p>


</div>









<div className="score-card">


<h3>

✏️ Request Changes

</h3>


<p>

Raise assessment review requests

</p>


</div>








</div>









</ChartCard>









</DashboardLayout>


);


}



export default CompanyDashboard;