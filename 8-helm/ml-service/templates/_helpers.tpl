{{- define "ml-service.name" -}}
{{- .Chart.Name -}}
{{- end -}}

{{- define "ml-service.fullname" -}}
{{- printf "%s-%s" .Release.Name .Chart.Name | trunc 63 | trimSuffix "-" -}}
{{- end -}}
