import { Building2, Globe, MapPin, Phone, Mail, Target, Briefcase, MessageSquare } from 'lucide-react';

const CompanyCard = ({ company }) => {
  if (!company) return null;

  return (
    <div className="bg-white rounded-2xl shadow-sm border border-slate-200 overflow-hidden">
      {/* Header Profile */}
      <div className="bg-slate-50 border-b border-slate-200 p-6 sm:p-8 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <h3 className="text-2xl font-bold text-slate-900 flex items-center">
            {company.company_name}
          </h3>
          <div className="flex items-center text-brand-600 font-medium mt-1">
            <Globe className="w-4 h-4 mr-1.5" />
            <a href={company.website_name} target="_blank" rel="noopener noreferrer" className="hover:underline">
              {company.website_name}
            </a>
          </div>
        </div>
        <div className="flex flex-col gap-2 text-sm text-slate-600">
          {company.address && (
            <div className="flex items-center">
              <MapPin className="w-4 h-4 mr-2 text-slate-400" />
              {company.address}
            </div>
          )}
          {company.mobile_number && (
            <div className="flex items-center">
              <Phone className="w-4 h-4 mr-2 text-slate-400" />
              {company.mobile_number}
            </div>
          )}
        </div>
      </div>

      <div className="p-6 sm:p-8 grid grid-cols-1 md:grid-cols-2 gap-8">
        {/* Core Info */}
        <div className="space-y-6">
          <div>
            <div className="flex items-center text-slate-900 font-semibold mb-2">
              <Briefcase className="w-5 h-5 mr-2 text-brand-500" />
              Core Service
            </div>
            <p className="text-slate-600 leading-relaxed bg-slate-50 rounded-lg p-4 border border-slate-100">
              {company.core_service || "Not available"}
            </p>
          </div>

          <div>
            <div className="flex items-center text-slate-900 font-semibold mb-2">
              <Target className="w-5 h-5 mr-2 text-brand-500" />
              Target Customer
            </div>
            <p className="text-slate-600 leading-relaxed bg-slate-50 rounded-lg p-4 border border-slate-100">
              {company.target_customer || "Not available"}
            </p>
          </div>
        </div>

        {/* Prospecting Info */}
        <div className="space-y-6">
          <div>
            <div className="flex items-center text-slate-900 font-semibold mb-2">
              <MessageSquare className="w-5 h-5 mr-2 text-brand-500" />
              Probable Pain Point
            </div>
            <p className="text-slate-600 leading-relaxed bg-slate-50 rounded-lg p-4 border border-slate-100">
              {company.probable_pain_point || "Not available"}
            </p>
          </div>

          <div>
            <div className="flex items-center text-slate-900 font-semibold mb-2">
              <Mail className="w-5 h-5 mr-2 text-brand-500" />
              Outreach Opener
            </div>
            <div className="bg-brand-50 border border-brand-100 rounded-lg p-4">
              <p className="text-brand-900 italic leading-relaxed">
                "{company.outreach_opener || "Not available"}"
              </p>
            </div>
          </div>
          
          {company.mail && company.mail.length > 0 && (
            <div>
              <div className="flex items-center text-slate-900 font-semibold mb-2">
                <Mail className="w-4 h-4 mr-2 text-slate-400" />
                Contact Emails
              </div>
              <div className="flex flex-wrap gap-2">
                {company.mail.map((email, idx) => (
                  <span key={idx} className="inline-flex items-center px-2.5 py-1 rounded-md bg-slate-100 text-slate-700 text-sm font-medium border border-slate-200">
                    {email}
                  </span>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default CompanyCard;
